from django.core.management.base import BaseCommand
from users.models import CustomUser


class Command(BaseCommand):
    help = 'Create 20 users with realistic names and emails'

    def handle(self, *args, **kwargs):
        user_data = [
            {"name": "Ethan Carter", "email": "ethan.carter@scsa.ge"},
            {"name": "Olivia Walker", "email": "olivia.walker@scsa.ge"},
            {"name": "Liam Brooks", "email": "liam.brooks@scsa.ge"},
            {"name": "Emma Collins", "email": "emma.collins@scsa.ge"},
            {"name": "Noah Bennett", "email": "noah.bennett@scsa.ge"},
            {"name": "Ava Richardson", "email": "ava.richardson@scsa.ge"},
            {"name": "Lucas Peterson", "email": "lucas.peterson@scsa.ge"},
            {"name": "Mia Cooper", "email": "mia.cooper@scsa.ge"},
            {"name": "Benjamin Reed", "email": "benjamin.reed@scsa.ge"},
            {"name": "Charlotte Morgan", "email": "charlotte.morgan@scsa.ge"},
            {"name": "Henry Foster", "email": "henry.foster@scsa.ge"},
            {"name": "Grace Simmons", "email": "grace.simmons@scsa.ge"},
            {"name": "Daniel Powell", "email": "daniel.powell@scsa.ge"},
            {"name": "Scarlett Hughes", "email": "scarlett.hughes@scsa.ge"},
            {"name": "Jack Murphy", "email": "jack.murphy@scsa.ge"},
            {"name": "Ella Ross", "email": "ella.ross@scsa.ge"},
            {"name": "Samuel Bailey", "email": "samuel.bailey@scsa.ge"},
            {"name": "Victoria Gray", "email": "victoria.gray@scsa.ge"},
            {"name": "Nathan Parker", "email": "nathan.parker@scsa.ge"},
            {"name": "Hannah Evans", "email": "hannah.evans@scsa.ge"},
        ]

        shared_password = "Ragaca123"
        created_users = []

        for data in user_data:
            name_parts = data["name"].split(" ", 1)
            first_name = name_parts[0]
            last_name = name_parts[1] if len(name_parts) > 1 else ""

            if CustomUser.objects.filter(email=data["email"]).exists():
                self.stdout.write(self.style.WARNING(
                    f'{data["email"]} already exists. Skipping.'
                ))
                continue

            user = CustomUser.objects.create_user(
                username=data["email"].split("@")[0],
                email=data["email"],
                first_name=first_name,
                last_name=last_name,
                password=shared_password,
                is_active=True,
                is_staff=False,
            )

            created_users.append(user.email)
            self.stdout.write(
                self.style.SUCCESS(f"Created {user.email} - {first_name} {last_name}")
            )

        self.stdout.write(
            self.style.SUCCESS(f"\n✅ Total users created: {len(created_users)}")
        )