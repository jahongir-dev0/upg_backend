"""
Steam social-auth pipeline.
Steam profilidan avatar, username va steam_id ni saqlaydi.
"""


def save_steam_profile(backend, user, response, *args, **kwargs):
    """
    Steam OpenID callback'dan user ma'lumotlarini to'ldiradi.
    Steam API response ichidagi player dict'dan foydalanadi.
    """
    if backend.name != 'steam':
        return

    # Steam API player ma'lumotlari
    player = response.get('player', {})

    changed = False

    # Steam64 ID
    steam_id = response.get('steamid') or player.get('steamid')
    if steam_id and not user.steam_id:
        user.steam_id = steam_id
        changed = True

    # Avatar (full size)
    avatar_url = player.get('avatarfull') or player.get('avatarmedium') or player.get('avatar')
    if avatar_url and not user.avatar:
        user.avatar = avatar_url
        changed = True

    # Steam profile URL
    profile_url = player.get('profileurl')
    if profile_url and not user.steam_url:
        user.steam_url = profile_url
        changed = True

    # Username — Steam'dan olinadi agar hali o'rnatilmagan bo'lsa
    persona_name = player.get('personaname')
    if persona_name and (not user.username or user.username.startswith('steam_')):
        # Unique username yasaymiz
        base_name = persona_name[:30]
        username = base_name
        from django.contrib.auth import get_user_model
        User = get_user_model()
        counter = 1
        while User.objects.filter(username=username).exclude(pk=user.pk).exists():
            username = f"{base_name}_{counter}"
            counter += 1
        user.username = username
        changed = True

    if changed:
        user.save()
