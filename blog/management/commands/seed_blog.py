import random

from django.core.management.base import BaseCommand
from faker import Faker
from blog.models import Author, Blog, Entry


class Command(BaseCommand):
    help = "Usuwa blogi, autorów i wpisy, a potem tworzy nowe dane testowe."

    def add_arguments(self, parser):
        parser.add_argument(
            "--wpisy",
            type=int,
            default=50,
            help="Liczba wpisów (domyślnie 50)"
        )

    def handle(self, *args, **options):
        fake = Faker("pl_PL")

        self.stdout.write(
            f"Usuwam stare dane (wpisów: {Entry.objects.count()})..."
        )

        Blog.objects.all().delete()
        Author.objects.all().delete()

        blogs = [
            Blog.objects.create(
                name="Blog Techniczny",
                tagline="Python i Django w praktyce"
            ),
            Blog.objects.create(
                name="Blog Kulinarny",
                tagline="Przepisy na każdy dzień"
            ),
            Blog.objects.create(
                name="Blog Podróżniczy",
                tagline="Relacje z wyjazdów"
            ),
        ]

        authors = [
            Author.objects.create(
                name=f"{fake.first_name()} {fake.last_name()}",
                email=fake.email()
            )
            for _ in range(10)
        ]

        for _ in range(options["wpisy"]):
            entry = Entry.objects.create(
                blog=random.choice(blogs),
                headline=fake.sentence(nb_words=5).rstrip("."),
                body_text="\n\n".join(fake.paragraphs(nb=3)),
                pub_date=fake.date_between(
                    start_date="-1y", end_date="today"
                ),
                rating=random.randint(1, 10),
                number_of_comments=random.randint(0, 40),
            )

            entry.authors.set(
                random.sample(authors, k=random.randint(1, 2))
            )

        self.stdout.write(self.style.SUCCESS(
            f"Gotowe. Blogi: {len(blogs)}, autorzy: {len(authors)}, wpisy: {options['wpisy']}"
        ))