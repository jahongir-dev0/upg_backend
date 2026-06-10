"""
Boshlang'ich ma'lumotlarni yaratish.
Ishlatish: python manage.py seed_data
"""
from django.core.management.base import BaseCommand
from core.models import SiteSettings, HelpFAQ
from servers.models import ServerCategory, Server
from shop.models import ProductCategory, Product


class Command(BaseCommand):
    help = "Sayt uchun boshlang'ich ma'lumotlarni yaratadi (kategoriyalar, serverlar, FAQ, shop)"

    def handle(self, *args, **options):
        self.stdout.write('⏳ Boshlang\'ich ma\'lumotlar yaratilmoqda...\n')

        # ─── Site Settings ────────────────────────────────────────────
        settings, created = SiteSettings.objects.get_or_create(pk=1)
        if created:
            self.stdout.write(self.style.SUCCESS('✅ SiteSettings yaratildi'))
        else:
            self.stdout.write('ℹ️  SiteSettings allaqachon mavjud')

        # ─── Server Categories ────────────────────────────────────────
        categories_data = [
            {'name': '5X5', 'slug': 'competitive', 'icon': '⚔️'},
            {'name': 'DM', 'slug': 'deathmatch', 'icon': '💀'},
            {'name': 'RETAKE', 'slug': 'retake', 'icon': '🎯'},
            {'name': 'AWP', 'slug': 'awp', 'icon': '🔫'},
            {'name': 'SURF', 'slug': 'surf', 'icon': '🏄'},
            {'name': 'BHOP', 'slug': 'bhop', 'icon': '🐰'},
            {'name': 'KZ', 'slug': 'kz', 'icon': '🧗'},
            {'name': '2X2', 'slug': '2x2', 'icon': '👥'},
            {'name': 'ARENA', 'slug': 'arena', 'icon': '🏟️'},
            {'name': 'HNS', 'slug': 'hns', 'icon': '🏃'},
            {'name': 'PISTOL', 'slug': 'pistol', 'icon': '🔫'},
            {'name': 'DEATHRUN', 'slug': 'deathrun', 'icon': '☠️'},
        ]
        for cat_data in categories_data:
            _, created = ServerCategory.objects.get_or_create(
                slug=cat_data['slug'], defaults=cat_data
            )
        self.stdout.write(self.style.SUCCESS(f'✅ {len(categories_data)} server kategoriya yaratildi'))

        # ─── Servers ─────────────────────────────────────────────────
        maps = ['de_dust2', 'de_mirage', 'de_inferno', 'de_nuke', 'de_overpass', 'de_ancient']
        categories = list(ServerCategory.objects.all())
        servers_created = 0

        for i, cat in enumerate(categories[:8]):
            for j in range(3):
                idx = i * 3 + j
                max_players = 10 if cat.slug == 'competitive' else 4 if cat.slug == '2x2' else 24
                server, created = Server.objects.get_or_create(
                    name=f'{cat.name} #{200 + idx}',
                    defaults={
                        'ip_address': f'185.196.{100 + i}.{10 + j}',
                        'port': 27015 + j,
                        'category': cat,
                        'map_name': maps[idx % len(maps)],
                        'max_players': max_players,
                        'current_players': 0,
                        'status': 'online',
                        'is_premium': j == 2,
                        'price_per_hour': 2000 if cat.slug == 'competitive' else 1500,
                    }
                )
                if created:
                    servers_created += 1

        self.stdout.write(self.style.SUCCESS(f'✅ {servers_created} server yaratildi'))

        # ─── FAQ ─────────────────────────────────────────────────────
        faq_data = [
            {
                'question': "Serverga qanday ulanaman?",
                'answer': "Server kartochkasidagi \"Ulanish\" tugmasini bosing yoki IP manzilni nusxalab CS2 konsoliga \"connect IP\" yozing. Steam o'rnatilgan bo'lishi kerak.",
                'icon': 'server',
                'order': 1,
            },
            {
                'question': "Server ijarasi qanday ishlaydi?",
                'answer': "Serverlar sahifasida kerakli serverni tanlang, soat miqdorini belgilang va buyurtma bering. Balans yetarli bo'lsa, server darhol faollashadi va siz belgilangan vaqt davomida foydalanishingiz mumkin.",
                'icon': 'credit_card',
                'order': 2,
            },
            {
                'question': "Premium obuna nima beradi?",
                'answer': "Premium foydalanuvchilar maxsus serverlarga kirish, ustuvor navbat, VIP badge va eksklyuziv rejimlardan foydalanish imkoniyatiga ega. Bundan tashqari, yuqoriroq HS va K/D ko'rsatkichlari uchun maxsus mukofotlar ham bor.",
                'icon': 'shield',
                'order': 3,
            },
            {
                'question': "Balansni qanday to'ldiraman?",
                'answer': "Hozircha balans to'ldirish administratorlar orqali amalga oshiriladi. Telegram guruhimizga yozing: @upg_support. Tez kunda onlayn to'lov tizimi ishga tushiriladi.",
                'icon': 'credit_card',
                'order': 4,
            },
            {
                'question': "Qo'llab-quvvatlash xizmatiga qanday murojaat qilaman?",
                'answer': "Telegram guruhimiz orqali yoki support@upg.uz elektron pochta manziliga yozing. Biz 24 soat ichida javob beramiz. Discord serverimizda ham yordam olishingiz mumkin.",
                'icon': 'message',
                'order': 5,
            },
            {
                'question': "Liderlar jadvaliga qanday tushaman?",
                'answer': "Liderlar jadvali avtomatik yangilanadi. Serverlarimizda o'ynang, kills/wins to'plang va reytingingiz oshadi. Top 50 ga kirsangiz jadvalda ko'rinasiz.",
                'icon': 'trophy',
                'order': 6,
            },
        ]
        for faq in faq_data:
            HelpFAQ.objects.get_or_create(
                question=faq['question'], defaults=faq
            )
        self.stdout.write(self.style.SUCCESS(f'✅ {len(faq_data)} FAQ savol yaratildi'))

        # ─── Shop Categories & Products ───────────────────────────────
        shop_cats = [
            {'name': 'Obunalar', 'slug': 'subscriptions', 'icon': '⭐', 'order': 1},
            {'name': 'Server ijarasi', 'slug': 'server-rental', 'icon': '🖥️', 'order': 2},
            {'name': 'Balans', 'slug': 'balance', 'icon': '💰', 'order': 3},
        ]
        for sc in shop_cats:
            ProductCategory.objects.get_or_create(slug=sc['slug'], defaults=sc)

        sub_cat = ProductCategory.objects.get(slug='subscriptions')
        rental_cat = ProductCategory.objects.get(slug='server-rental')
        balance_cat = ProductCategory.objects.get(slug='balance')

        products_data = [
            {
                'name': 'Premium Oylik',
                'slug': 'premium-monthly',
                'description': "Bir oylik Premium obuna. Maxsus serverlar, VIP badge, ustuvor navbat va eksklyuziv rejimlar.",
                'short_description': 'Barcha premium imkoniyatlar 1 oy uchun',
                'category': sub_cat,
                'product_type': 'subscription',
                'price': 49000,
                'original_price': 69000,
                'duration': 'monthly',
                'features': ['Maxsus serverlar', 'VIP badge', 'Ustuvor navbat', 'Eksklyuziv rejimlar', 'Support priority'],
                'is_popular': True,
                'order': 1,
            },
            {
                'name': 'Premium Yillik',
                'slug': 'premium-yearly',
                'description': "Yillik Premium obuna — eng foydali variant! 12 oy uchun 40% chegirma.",
                'short_description': '12 oy Premium — 40% tejash',
                'category': sub_cat,
                'product_type': 'subscription',
                'price': 349000,
                'original_price': 588000,
                'duration': 'yearly',
                'features': ['Barcha oylik imkoniyatlar', '40% chegirma', 'Maxsus yearly badge', 'Beta funksiyalarga kirish'],
                'is_popular': False,
                'order': 2,
            },
            {
                'name': 'Server ijara — 24 soat',
                'slug': 'server-rental-24h',
                'description': "Shaxsiy CS2 serverni 24 soatga ijaraga oling. Istalgan xarita, istalgan rejim.",
                'short_description': '24 soatlik shaxsiy server',
                'category': rental_cat,
                'product_type': 'server_rental',
                'price': 35000,
                'duration': 'daily',
                'features': ['10 o\'rinli server', 'Istalgan xarita', 'Admin panel', 'RCON kirish'],
                'is_popular': True,
                'order': 3,
            },
            {
                'name': 'Server ijara — 7 kun',
                'slug': 'server-rental-7d',
                'description': "Bir haftalik shaxsiy server. Turnirlar va jamoaviy mashqlar uchun ideal.",
                'short_description': '7 kunlik shaxsiy server',
                'category': rental_cat,
                'product_type': 'server_rental',
                'price': 180000,
                'original_price': 245000,
                'duration': 'weekly',
                'features': ['10 o\'rinli server', 'Istalgan xarita', 'Admin panel', 'RCON kirish', 'Custom config'],
                'is_popular': False,
                'order': 4,
            },
            {
                'name': 'Balans 50,000 UZS',
                'slug': 'balance-50k',
                'description': "Hisobingizga 50,000 UZS qo'shiladi.",
                'short_description': "Hisobga 50,000 UZS",
                'category': balance_cat,
                'product_type': 'balance',
                'price': 50000,
                'duration': 'once',
                'features': ['Tezkor qo\'shiladi', 'Server ijarasi uchun', 'Premium sotib olish uchun'],
                'is_popular': False,
                'order': 5,
            },
            {
                'name': 'Balans 100,000 UZS',
                'slug': 'balance-100k',
                'description': "Hisobingizga 100,000 UZS qo'shiladi. +10,000 bonus!",
                'short_description': "100,000 + 10,000 bonus UZS",
                'category': balance_cat,
                'product_type': 'balance',
                'price': 100000,
                'duration': 'once',
                'features': ['110,000 UZS hisobga', '10% bonus', 'Tezkor qo\'shiladi'],
                'is_popular': True,
                'order': 6,
            },
        ]
        for prod in products_data:
            Product.objects.get_or_create(
                slug=prod['slug'], defaults=prod
            )
        self.stdout.write(self.style.SUCCESS(f'✅ {len(products_data)} mahsulot yaratildi'))

        self.stdout.write(self.style.SUCCESS('\n🎉 Barcha boshlang\'ich ma\'lumotlar muvaffaqiyatli yaratildi!'))
        self.stdout.write(self.style.WARNING('\n💡 Admin panel: http://localhost:8000/admin/'))
        self.stdout.write(self.style.WARNING('   Superuser yaratish: python manage.py createsuperuser'))
