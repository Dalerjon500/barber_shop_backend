import os
from datetime import time

from dotenv import load_dotenv

load_dotenv(override=True)

from app.core.database import SessionLocal
from app.core.security import hash_password
from app.models.enums import UserRole
from app.models.user import User
from app.services.user_service import UserService


DEFAULT_PASSWORD = "12345678"

BARBERS = [
    {
        "full_name": "Akmal Karimov",
        "email": "akmal.barber@gmail.com",
        "phone_number": "+998901112233",
        "avatar": "https://images.unsplash.com/photo-1621605815971-fbc98d665033?auto=format&fit=crop&w=900&q=80",
        "gallery_images": [
            "https://images.unsplash.com/photo-1512690459411-b9245aed614b?auto=format&fit=crop&w=1200&q=80",
            "https://images.unsplash.com/photo-1599351431202-1e0f0137899a?auto=format&fit=crop&w=1200&q=80",
        ],
        "specialty": "Skin fade va beard design",
        "bio": "Aniq fade, sharp kontur va soqol dizayni bo'yicha ishlaydi. Har mijozga yuz shakliga mos uslub tavsiya qiladi.",
        "location_text": "Buxoro City, Buxoro",
        "location_lat": 39.7747,
        "location_lng": 64.4286,
        "work_start_time": time(9, 0),
        "work_end_time": time(19, 0),
        "services": [
            {
                "name": "Skin Fade",
                "price": 90000,
                "discount_price": None,
                "promotion_text": None,
                "duration_minutes": 50,
            },
            {
                "name": "Haircut + Beard",
                "price": 140000,
                "discount_price": 120000,
                "promotion_text": "Hafta ichi chegirma",
                "duration_minutes": 75,
            },
        ],
    },
    {
        "full_name": "Javohir Saidov",
        "email": "javohir.barber@gmail.com",
        "phone_number": "+998902223344",
        "avatar": "https://images.unsplash.com/photo-1595152772835-219674b2a8a6?auto=format&fit=crop&w=900&q=80",
        "gallery_images": [
            "https://images.unsplash.com/photo-1562004760-aceed7bb0fe3?auto=format&fit=crop&w=1200&q=80",
            "https://images.unsplash.com/photo-1622288432450-277d0fef5ed6?auto=format&fit=crop&w=1200&q=80",
        ],
        "specialty": "Classic haircut va hot towel shave",
        "bio": "Klassik erkaklar soch turmagi, toza soqol olish va premium parvarish xizmatlariga ixtisoslashgan.",
        "location_text": "Mustaqillik ko'chasi, Buxoro",
        "location_lat": 39.7681,
        "location_lng": 64.4218,
        "work_start_time": time(10, 0),
        "work_end_time": time(20, 0),
        "services": [
            {
                "name": "Classic Haircut",
                "price": 75000,
                "discount_price": None,
                "promotion_text": None,
                "duration_minutes": 45,
            },
            {
                "name": "Hot Towel Shave",
                "price": 80000,
                "discount_price": None,
                "promotion_text": None,
                "duration_minutes": 40,
            },
        ],
    },
    {
        "full_name": "Sardor Nurmatov",
        "email": "sardor.barber@gmail.com",
        "phone_number": "+998903334455",
        "avatar": "https://images.unsplash.com/photo-1560250097-0b93528c311a?auto=format&fit=crop&w=900&q=80",
        "gallery_images": [
            "https://images.unsplash.com/photo-1521590832167-7bcbfaa6381f?auto=format&fit=crop&w=1200&q=80",
            "https://images.unsplash.com/photo-1622296089863-eb7fc530daa8?auto=format&fit=crop&w=1200&q=80",
        ],
        "specialty": "Textured crop va modern styling",
        "bio": "Yoshlar uchun zamonaviy crop, taper va styling finishlarini tez va sifatli bajaradi.",
        "location_text": "Bahouddin Naqshband ko'chasi, Buxoro",
        "location_lat": 39.7779,
        "location_lng": 64.4125,
        "work_start_time": time(11, 0),
        "work_end_time": time(21, 0),
        "services": [
            {
                "name": "Textured Crop",
                "price": 95000,
                "discount_price": None,
                "promotion_text": None,
                "duration_minutes": 55,
            },
            {
                "name": "Low Taper",
                "price": 85000,
                "discount_price": None,
                "promotion_text": None,
                "duration_minutes": 50,
            },
        ],
    },
    {
        "full_name": "Bekzod Tursunov",
        "email": "bekzod.barber@gmail.com",
        "phone_number": "+998904445566",
        "avatar": "https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?auto=format&fit=crop&w=900&q=80",
        "gallery_images": [
            "https://images.unsplash.com/photo-1585747860715-2ba37e788b70?auto=format&fit=crop&w=1200&q=80",
            "https://images.unsplash.com/photo-1503951914875-452162b0f3f1?auto=format&fit=crop&w=1200&q=80",
        ],
        "specialty": "Scissors cut va business style",
        "bio": "Qaychi bilan ishlashda tajribali. Ishbilarmon va sipo ko'rinishdagi haircutlarni yaxshi chiqaradi.",
        "location_text": "Ibn Sino ko'chasi, Buxoro",
        "location_lat": 39.7822,
        "location_lng": 64.4351,
        "work_start_time": time(8, 30),
        "work_end_time": time(18, 30),
        "services": [
            {
                "name": "Scissors Cut",
                "price": 100000,
                "discount_price": None,
                "promotion_text": None,
                "duration_minutes": 60,
            },
            {
                "name": "Business Package",
                "price": 150000,
                "discount_price": 135000,
                "promotion_text": "Haircut va soqol parvarishi",
                "duration_minutes": 80,
            },
        ],
    },
    {
        "full_name": "Sherzod Aliyev",
        "email": "sherzod.barber@gmail.com",
        "phone_number": "+998905556677",
        "avatar": "https://images.unsplash.com/photo-1531891437562-4301cf35b7e4?auto=format&fit=crop&w=900&q=80",
        "gallery_images": [
            "https://images.unsplash.com/photo-1621605815971-fbc98d665033?auto=format&fit=crop&w=1200&q=80",
            "https://images.unsplash.com/photo-1593702275687-f8b402bf1fb5?auto=format&fit=crop&w=1200&q=80",
        ],
        "specialty": "Kids haircut va family service",
        "bio": "Bolalar va oilaviy mijozlar bilan xotirjam ishlaydi. Oddiy, ozoda va tez xizmat beradi.",
        "location_text": "Galaosiyo yo'li, Buxoro",
        "location_lat": 39.7912,
        "location_lng": 64.4043,
        "work_start_time": time(9, 30),
        "work_end_time": time(18, 0),
        "services": [
            {
                "name": "Kids Haircut",
                "price": 55000,
                "discount_price": None,
                "promotion_text": None,
                "duration_minutes": 30,
            },
            {
                "name": "Family Combo",
                "price": 170000,
                "discount_price": 150000,
                "promotion_text": "Ota va bola uchun",
                "duration_minutes": 85,
            },
        ],
    },
    {
        "full_name": "Diyorbek Rasulov",
        "email": "diyorbek.barber@gmail.com",
        "phone_number": "+998906667788",
        "avatar": "https://images.unsplash.com/photo-1506794778202-cad84cf45f1d?auto=format&fit=crop&w=900&q=80",
        "gallery_images": [
            "https://images.unsplash.com/photo-1622286342621-4bd786c2447c?auto=format&fit=crop&w=1200&q=80",
            "https://images.unsplash.com/photo-1622296089863-eb7fc530daa8?auto=format&fit=crop&w=1200&q=80",
        ],
        "specialty": "Premium grooming va relax package",
        "bio": "Premium grooming, yuz parvarishi va relax paketlar orqali to'liq barber tajribasini beradi.",
        "location_text": "Nodir Devonbegi ko'chasi, Buxoro",
        "location_lat": 39.7753,
        "location_lng": 64.4191,
        "work_start_time": time(12, 0),
        "work_end_time": time(22, 0),
        "services": [
            {
                "name": "Premium Grooming",
                "price": 160000,
                "discount_price": None,
                "promotion_text": None,
                "duration_minutes": 80,
            },
            {
                "name": "Relax Package",
                "price": 190000,
                "discount_price": 170000,
                "promotion_text": "Premium parvarish paketi",
                "duration_minutes": 95,
            },
        ],
    },
]


def upsert_admin(user_service: UserService) -> None:
    admin_email = os.getenv("ADMIN_EMAIL", "").strip().lower()
    admin_password = os.getenv("ADMIN_PASSWORD", "").strip()
    admin_full_name = os.getenv("ADMIN_FULL_NAME", "Admin").strip()

    if not admin_email or not admin_password:
        print("ADMIN_EMAIL yoki ADMIN_PASSWORD .env ichida topilmadi, admin skip qilindi")
        return

    existing_admin = user_service.get_by_email(admin_email)
    if existing_admin:
        existing_admin.full_name = admin_full_name
        existing_admin.password_hash = hash_password(admin_password)
        existing_admin.role = UserRole.ADMIN
        existing_admin.is_active = True
        user_service.db.add(existing_admin)
        user_service.commit()
        print("Admin yangilandi")
        return

    user_service.create_admin(admin_full_name, admin_email, admin_password)
    print("Admin yaratildi")


def apply_barber_data(barber: User, barber_data: dict[str, object]) -> None:
    barber.full_name = str(barber_data["full_name"])
    barber.phone_number = str(barber_data["phone_number"])
    barber.password_hash = hash_password(DEFAULT_PASSWORD)
    barber.role = UserRole.BARBER
    barber.avatar = str(barber_data["avatar"])
    barber.gallery_images = list(barber_data["gallery_images"])
    barber.specialty = str(barber_data["specialty"])
    barber.bio = str(barber_data["bio"])
    barber.location_text = str(barber_data["location_text"])
    barber.location_lat = float(barber_data["location_lat"])
    barber.location_lng = float(barber_data["location_lng"])
    barber.work_start_time = barber_data["work_start_time"]
    barber.work_end_time = barber_data["work_end_time"]
    barber.services = list(barber_data["services"])
    barber.is_active = True


def seed_barbers(user_service: UserService) -> tuple[int, int]:
    created_count = 0
    updated_count = 0

    for barber_data in BARBERS:
        email = str(barber_data["email"]).strip().lower()
        barber = user_service.get_by_email(email)

        if barber is None:
            barber = User(email=email)
            created_count += 1
        else:
            updated_count += 1

        apply_barber_data(barber, barber_data)
        user_service.db.add(barber)

    user_service.commit()
    return created_count, updated_count


def main() -> None:
    db = SessionLocal()
    try:
        user_service = UserService(db)
        upsert_admin(user_service)
        created_count, updated_count = seed_barbers(user_service)
        print(f"{created_count} ta barber yaratildi, {updated_count} ta barber yangilandi")
        print(f"Barberlar uchun parol: {DEFAULT_PASSWORD}")
    finally:
        db.close()


if __name__ == "__main__":
    main()
