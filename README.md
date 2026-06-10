# UPG.UZ Backend

CS2 serverlar platformasi uchun Django REST API  
**Auth: Faqat Steam OpenID** (email/parol yo'q)

---

## Tezkor ishga tushirish

```bash
# 1. Dependencylarni o'rnatish
pip install -r requirements.txt

# 2. .env faylni yaratish
cp .env.example .env
# .env ichida STEAM_API_KEY ni to'ldiring (https://steamcommunity.com/dev/apikey)

# 3. Migratsiya
python manage.py migrate

# 4. Superuser (admin panel uchun)
python manage.py createsuperuser

# 5. Ishga tushirish
python manage.py runserver
```

---

## API Endpoints

### 🔐 Steam Auth Flow

```
1. Frontend  →  GET  /auth/login/steam/
               (social_django Steam'ga redirect qiladi)

2. Steam     →  GET  /auth/complete/steam/
               (social_django callback, session o'rnatadi)

3. Frontend  →  POST /api/auth/steam/token/
               (Session → JWT exchange)
               Returns: { access, refresh, user }

4. Keyingi so'rovlar: Header: Authorization: Bearer <access_token>
```

### Auth
| Method | URL | Auth | Tavsif |
|--------|-----|------|--------|
| GET  | `/auth/login/steam/` | — | Steam'ga redirect |
| GET  | `/auth/complete/steam/` | — | Steam callback (auto) |
| POST | `/api/auth/steam/token/` | Session | JWT olish |
| GET  | `/api/auth/me/` | JWT | Joriy user |
| GET/PATCH | `/api/auth/profile/` | JWT | Profil ko'rish/yangilash |
| POST | `/api/auth/token/refresh/` | — | JWT yangilash |
| POST | `/api/auth/logout/` | JWT | Chiqish (blacklist) |

### Servers
| Method | URL | Tavsif |
|--------|-----|--------|
| GET | `/api/servers/` | Barcha serverlar |
| GET | `/api/servers/?status=online` | Online serverlar |
| GET | `/api/servers/?category=5x5` | Kategoriya bo'yicha |
| GET | `/api/servers/?search=dust2` | Qidirish |
| GET | `/api/servers/?is_premium=true` | Premium serverlar |
| GET | `/api/servers/stats/` | Umumiy statistika |
| GET | `/api/servers/categories/` | Kategoriyalar |
| GET | `/api/servers/<id>/` | Bitta server |

### Orders
| Method | URL | Auth | Tavsif |
|--------|-----|------|--------|
| GET  | `/api/orders/` | JWT | Barcha buyurtmalar |
| GET  | `/api/orders/active/` | JWT | Faol buyurtmalar |
| POST | `/api/orders/create/` | JWT | Yangi buyurtma |
| GET  | `/api/orders/<id>/` | JWT | Bitta buyurtma |
| POST | `/api/orders/<id>/cancel/` | JWT | Bekor qilish |

### Leaderboard
| Method | URL | Tavsif |
|--------|-----|--------|
| GET | `/api/leaderboard/` | Top 50 o'yinchi |

---

## Frontend integratsiya

```javascript
const API = 'http://localhost:8000';

// 1. Steam login tugmasi
window.location.href = `${API}/auth/login/steam/`;

// 2. Steam callback sahifasida (frontend /auth/steam/callback route'i)
const res = await fetch(`${API}/api/auth/steam/token/`, {
  method: 'POST',
  credentials: 'include',  // session cookie uchun muhim!
});
const { access, refresh, user } = await res.json();
localStorage.setItem('upg_access', access);
localStorage.setItem('upg_refresh', refresh);

// 3. Auth so'rovlar
const me = await fetch(`${API}/api/auth/me/`, {
  headers: { Authorization: `Bearer ${localStorage.getItem('upg_access')}` }
});
```

---

## .gitignore (muhim!)

```
.env
db.sqlite3
media/
staticfiles/
__pycache__/
*.pyc
```
