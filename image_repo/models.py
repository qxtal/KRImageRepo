from django.db import models

class Image(models.Model):
    pass #todo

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

    content_profanity   = models.BooleanField() #  0
    content_adult       = models.BooleanField() #  1
    content_crude       = models.BooleanField() #  2
    content_horror      = models.BooleanField() #  3
    # <reserved for future use>                 #  4
    # <reserved for future use>                 #  5
    tag_stock_photo     = models.BooleanField() #  6
    tag_illustration    = models.BooleanField() #  7
    tag_meme            = models.BooleanField() #  8
    tag_games           = models.BooleanField() #  9
    tag_movies_tv       = models.BooleanField() # 10
    tag_food            = models.BooleanField() # 11
    tag_weird           = models.BooleanField() # 12
    tag_music           = models.BooleanField() # 13
    tag_anime           = models.BooleanField() # 14
    tag_furry           = models.BooleanField() # 15
    # <reserved for future use>                 # 16
    # <reserved for future use>                 # 17
    # <reserved for future use>                 # 18
    # <reserved for future use>                 # 19
    # <reserved for future use>                 # 20
    # <reserved for future use>                 # 21
    # <reserved for future use>                 # 22
    # <reserved for future use>                 # 23
    # <reserved for future use>                 # 24
    # <reserved for future use>                 # 25
    # <reserved for future use>                 # 26
    # <reserved for future use>                 # 27
    # <reserved for future use>                 # 28
    meta_debug          = models.BooleanField() # 29
    meta_redacted       = models.BooleanField() # 30
    meta_user_submitted = models.BooleanField() # 31
    # <reserved for future use>                 # 32