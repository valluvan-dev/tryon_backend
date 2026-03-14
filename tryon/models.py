from django.db import models

class TryOnJob(models.Model):
    job_id = models.CharField(max_length=255)
    status = models.CharField(max_length=50, default="processing")
    created_at = models.DateTimeField(auto_now_add=True)

#