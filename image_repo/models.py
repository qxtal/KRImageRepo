from pathlib import Path

from django.db import models

class Image(models.Model):
    image = models.ImageField()
    image_id = models.CharField(max_length=8, unique=True)

    source_name = models.CharField(max_length=256)
    # source hash (md5) is unique because we don't want duplicate images.
    source_hash = models.CharField(max_length=32, unique=True)

    is_approved = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    

class Flags(models.Model):
    image = models.OneToOneField(
        Image, on_delete = models.CASCADE, primary_key=True
    )

    # IMPORTANT: Please refer to the image flags specification.
    # Ideally we should keep the order of the fields exact and correct, as to
    # prevent field ordering getting mixed up once they're compressed into a
    # bit-field for the game later on.

    # NOTE: Some of these fields might be swapped around and moved later on.
    # The specification is still a WIP (and I also want to avoid overly
    # compilating the tagging system and causing scope creep... x.x)

    content_profanity   = models.BooleanField(default=False) #  0
    content_adult       = models.BooleanField(default=False) #  1
    content_crude       = models.BooleanField(default=False) #  2
    content_horror      = models.BooleanField(default=False) #  3
    # <reserved for future use>                              #  4
    # <reserved for future use>                              #  5
    tag_stock_photo     = models.BooleanField(default=False) #  6
    tag_illustration    = models.BooleanField(default=False) #  7
    tag_meme            = models.BooleanField(default=False) #  8
    tag_games           = models.BooleanField(default=False) #  9
    tag_movies_tv       = models.BooleanField(default=False) # 10
    tag_food            = models.BooleanField(default=False) # 11
    tag_weird           = models.BooleanField(default=False) # 12
    tag_music           = models.BooleanField(default=False) # 13
    tag_anime           = models.BooleanField(default=False) # 14
    tag_furry           = models.BooleanField(default=False) # 15
    # <reserved for future use>                              # 16
    # <reserved for future use>                              # 17
    # <reserved for future use>                              # 18
    # <reserved for future use>                              # 19
    # <reserved for future use>                              # 20
    # <reserved for future use>                              # 21
    # <reserved for future use>                              # 22
    # <reserved for future use>                              # 23
    # <reserved for future use>                              # 24
    # <reserved for future use>                              # 25
    # <reserved for future use>                              # 26
    # <reserved for future use>                              # 27
    meta_debug          = models.BooleanField(default=False) # 28
    meta_redacted       = models.BooleanField(default=False) # 29
    meta_user_submitted = models.BooleanField(default=False) # 30
    # <reserved for future use>                              # 31

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name_plural = "flags" # simple fix for the double-S

class Upload(models.Model):
    class Status(models.TextChoices):
        PENDING = "pending", "Pending"
        PROCESSING = "processing", "Processing"
        OK = "ok", "OK"
        ERROR = "error", "Error"
    
    file = models.FileField(upload_to="temp/")
    status = models.CharField(
        max_length=16,
        choices=Status.choices,
        default=Status.PENDING,
        editable=False,
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return Path(self.file.name).name

    @property
    def is_zip(self):
        return Path(self.file.name).suffix.lower() == ".zip"