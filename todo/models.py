from django.db import models
from django.utils.timezone import now
# Create your models here.


class Todo(models.Model):
    name = models.CharField(max_length=255)
    is_completed = models.BooleanField(default=False)
    deleted_at = models.DateTimeField(null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)



    def  __str__(self):
        if(self.is_completed):
            taskStatus = "completed ✅"
        else:
            taskStatus = "pending 🕒"

        return f"{self.name.title()} is {taskStatus}"

    def soft_delete(self):
        self.deleted_at = now()
        self.save(update_fields=['deleted_at'])


    @classmethod
    def active(cls):
        return cls.objects.filter(deleted_at__isnull = True)