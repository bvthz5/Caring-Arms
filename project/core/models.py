from django.db import models

class User(models.Model):
    full_name = models.CharField(max_length=100)
    address = models.TextField()
    phone_number = models.CharField(max_length=20)
    email = models.EmailField(unique=True)
    country = models.CharField(max_length=100)
    username = models.CharField(max_length=50, unique=True)
    password = models.CharField(max_length=128)  # Plain text (⚠ not secure)

    def __str__(self):
        return self.username


class Organisation(models.Model):
    ORG_TYPES = [
        ("Orphanage", "Orphanage"),
        ("Old Age Home", "Old Age Home"),
    ]

    org_name = models.CharField(max_length=150)
    address = models.TextField()
    state = models.CharField(max_length=100)
    district = models.CharField(max_length=100)
    pincode = models.CharField(max_length=10)
    phone_number = models.CharField(max_length=20)
    organisation_type = models.CharField(max_length=20, choices=ORG_TYPES)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=128)  # Plain text (⚠ not secure)
    account_number = models.CharField(max_length=30)
    bank_name = models.CharField(max_length=100)
    branch = models.CharField(max_length=100)
    status = models.CharField(max_length=20, default="Not Verified")

    def __str__(self):
        return f"{self.org_name} ({self.organisation_type})"

class Community(models.Model):
    COMMU_TYPES = [
        ("Panchayat", "Panchayat"),
        ("Municipality", "Municipality"),
    ]

    commu_name = models.CharField(max_length=150)
    address = models.TextField()
    state = models.CharField(max_length=100)
    district = models.CharField(max_length=100)
    pincode = models.CharField(max_length=10)
    phone_number = models.CharField(max_length=20)
    under = models.CharField(max_length=20, choices=COMMU_TYPES)
    panch_or_munci = models.CharField(max_length=100, null=True, blank=True)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=128)  # Plain text (⚠ not secure)
    account_number = models.CharField(max_length=30)
    bank_name = models.CharField(max_length=100)
    branch = models.CharField(max_length=100)
    status = models.CharField(max_length=20, default="Not Verified")

    def __str__(self):
        return self.commu_name

# New Requirement table
class Requirement(models.Model):
    REQ_TYPES = [
        ("Fund", "Fund Donation"),
        ("Other", "Other Donation"),
    ]
    req_type = models.CharField(max_length=20, choices=REQ_TYPES)
    how_much = models.CharField(max_length=255)
    purpose = models.CharField(max_length=255)
    email = models.EmailField()
    status = models.CharField(max_length=20, default="Pending")

    def __str__(self):
        return f"{self.email} - {self.req_type} request"