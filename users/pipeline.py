"""
Steam social-auth pipeline.
Steam profilidan avatar, username va steam_id ni saqlaydi.
"""
import requests
from django.conf import settings


def save_steam_profile(backend, user, response, *args, **kwargs):
    """
    Steam OpenID callback'dan user ma'lumotlarini to'ldiradi.
    
    social-core ning yangi versiyasida response — SuccessResponse obyekti.
    Player ma'lumotlarini Steam Web API orqali olamiz.
    """
    if backend.name != 'steam':
        return

    # response dict yoki obyekt bo'lishi mumkin
    if hasattr(response, 'identity_url'):
        # SuccessResponse obyekti — steam_id ni URL dan ajratamiz
        identity_url = str(response.identity_url)
        # https://steamcommunity.com/openid/id/76561198045120564
        steam_id = identity_url.split('/')[-1] if '/id/' in identity_url else None
    elif isinstance(response, dict):
        steam_id = response.get('steamid') or None
        player = response.get('player', {})
    else:
        # Noma'lum format
        steam_id = None
        player = {}

    # Agar steam_id topilgan bo'lsa — Steam Web API dan profil olamiz
    player = {}
    if steam_id:
        api_key = getattr(settings, 'SOCIAL_AUTH_STEAM_API_KEY', '')
        if api_key:
            try:
                url = (
                    f"https://api.steampowered.com/ISteamUser/GetPlayerSummaries/v0002/"
                    f"?key={api_key}&steamids={steam_id}"
                )
                resp = requests.get(url, timeout=5)
                if resp.status_code == 200:
                    data = resp.json()
                    players = data.get('response', {}).get('players', [])
                    if players:
                        player = players[0]
            except Exception:
                pass

    changed = False

    # Steam64 ID saqlash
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
