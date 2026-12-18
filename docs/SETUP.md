# 📚 دليل الإعداد - PM.Cosmetics

## المتطلبات الأساسية

- **Node.js** 18+ و **npm** أو **yarn**
- **PostgreSQL** 14+
- **Redis** 7+
- **Docker** و **Docker Compose** (اختياري)
- **Git**

## 🚀 خطوات الإعداد

### 1️⃣ استنساخ المشروع

```bash
git clone https://github.com/shukrypeter79-max/pmcosmetics.git
cd pmcosmetics
```

### 2️⃣ تثبيت المتعلقات

```bash
# تثبيت جميع المتعلقات (workspaces)
npm install
```

### 3️⃣ إعداد متغيرات البيئة

```bash
# نسخ ملف البيئة النموذجي
cp .env.example .env.local

# ملء البيانات:
DATABASE_URL=\"postgresql://pmcosmetics:pmcosmetics123@localhost:5432/pmcosmetics\"
JWT_SECRET=\"your_super_secret_key_here\"
API_PORT=3001
NEXT_PUBLIC_API_URL=http://localhost:3001
STRIPE_PUBLIC_KEY=\"pk_test_...\"
STRIPE_SECRET_KEY=\"sk_test_...\"
```

### 4️⃣ تشغيل قاعدة البيانات و Redis

#### خيار أ: استخدام Docker

```bash
docker-compose up -d
```

هذا سيشغل:
- **PostgreSQL** على `localhost:5432`
- **Redis** على `localhost:6379`

#### خيار ب: التثبيت اليدوي

```bash
# macOS
brew install postgresql redis
brew services start postgresql
brew services start redis

# Linux
sudo apt-get install postgresql redis-server
sudo systemctl start postgresql
sudo systemctl start redis-server
```

### 5️⃣ إعداد قاعدة البيانات

```bash
# الانتقال إلى مجلد قاعدة البيانات
cd packages/database

# تثبيت Prisma CLI
npm install -g prisma

# دفع الـ schema إلى قاعدة البيانات
npm run push

# أو تشغيل migrations
npm run migrate

# توليد Prisma Client
npm run generate
```

### 6️⃣ تشغيل خوادم التطوير

```bash
# من جذر المشروع
npm run dev
```

سيشغل تلقائياً:
- ✅ **Backend API** على http://localhost:3001
- ✅ **Frontend Web** على http://localhost:3000

### 7️⃣ تشغيل تطبيق الموايال (اختياري)

```bash
cd apps/mobile
npm install

# iOS
npm run ios

# Android
npm run android

# Web
npm run web
```

## 🌐 الوصول إلى التطبيقات

| التطبيق | الرابط | الوصف |
|---------|--------|-------|
| 🛍️ **المتجر** | http://localhost:3000 | واجهة العميل |
| 🔌 **API** | http://localhost:3001 | خادم التطبيق |
| 📊 **Prisma Studio** | http://localhost:5555 | إدارة قاعدة البيانات |

## 📱 تسجيل حساب تجريبي

1. اذهب إلى http://localhost:3000/register
2. ملء بيانات التسجيل
3. اضغط \"إنشاء حساب\"
4. سيتم تحويلك تلقائياً إلى صفحة الدخول

## 🧪 الاختبار

```bash
# تشغيل الاختبارات
npm run test

# التحقق من الأخطاء
npm run lint

# تنسيق الكود
npm run format
```

## 🔄 أوامر مفيدة

```bash
# عرض قاعدة البيانات بصرياً
npm run db:studio

# إعادة تعيين قاعدة البيانات
cd packages/database && npx prisma db push --force-reset

# بناء جميع التطبيقات
npm run build

# تنظيف المتعلقات
rm -rf node_modules && npm install
```

## 🐛 استكشاف الأخطاء

### خطأ: قاعدة البيانات غير متصلة

```bash
# تحقق من اتصال PostgreSQL
psql -U pmcosmetics -d pmcosmetics

# أعد تشغيل Docker
docker-compose restart postgres
```

### خطأ: المنفذ قيد الاستخدام

```bash
# أوجد العملية التي تستخدم المنفذ
lsof -i :3001

# أوقفها
kill -9 <PID>
```

### خطأ: Prisma Client غير محدث

```bash
cd packages/database
npm run generate
```

## 📖 مراجع إضافية

- [Next.js Documentation](https://nextjs.org/docs)
- [Express.js Guide](https://expressjs.com/)
- [Prisma Documentation](https://www.prisma.io/docs/)
- [React Native Docs](https://reactnative.dev/)

## 🔔 الحصول على المساعدة

- 📧 البريد الإلكتروني: support@pmcosmetics.com
- 💬 WhatsApp: https://wa.me/201277981581
- 📋 Issues: GitHub Issues

---

**آخر تحديث**: 2026-08-11
