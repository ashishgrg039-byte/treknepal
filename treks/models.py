
from django.db import models
from django.contrib.auth.models import User
from django.utils.text import slugify


class Trek(models.Model):

    DIFFICULTY_CHOICES = [
        ('easy', 'Easy'),
        ('moderate', 'Moderate'),
        ('hard', 'Hard'),
    ]

    name = models.CharField(max_length=200)
    slug = models.SlugField(unique=True, blank=True)
    region = models.CharField(max_length=100)
    difficulty = models.CharField(
        max_length=20,
        choices=DIFFICULTY_CHOICES
    )
    duration_days = models.PositiveIntegerField()
    max_altitude_m = models.PositiveIntegerField()
    best_season = models.CharField(max_length=100)
    description = models.TextField()
    cover_image = models.ImageField(
        upload_to='treks/',
        blank=True,
        null=True
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)

        super().save(*args, **kwargs)

    def __str__(self):
        return self.name

    @property
    def average_rating(self):
        reviews = self.reviews.all()
        if reviews.exists():
            return round(
                sum(review.rating for review in reviews) / reviews.count(),
                1
            )
        return 0

    @property
    def review_count(self):
        return self.reviews.count()


class Review(models.Model):

    trek = models.ForeignKey(
        Trek,
        on_delete=models.CASCADE,
        related_name='reviews'
    )
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='trek_reviews'
    )
    rating = models.PositiveSmallIntegerField()
    comment = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('trek', 'user')
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.trek.name} - {self.rating}/5"

