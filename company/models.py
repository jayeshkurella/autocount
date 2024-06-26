import uuid
from salescustomer.BaseModel import *
from django.db.models.signals import post_save
from django.dispatch import receiver

# Create your models here.
class Company(BaseDateid):
    company_id = models.UUIDField(primary_key=True, default=uuid.uuid4)
    user = models.ForeignKey('registration.user', on_delete=models.SET_NULL, blank=True, null=True,related_name='user_companies')
    trial_company = models.CharField(max_length=50, blank=True, default='null', null=True)
    company_name = models.CharField(max_length=50, blank=True, default='null', null=True)
    alias_name = models.CharField(max_length=50, blank=True, default='null', null=True)
    address = models.CharField(max_length=100, blank=True, default='null', null=True)
    locality = models.CharField(max_length=100, blank=True, default='null', null=True)
    landmark = models.CharField(max_length=100, blank=True, default='null', null=True)
    pincode = models.BigIntegerField(blank=True, default=0, null=True)
    city = models.CharField(max_length=50, blank=True, default='null', null=True)
    state = models.CharField(max_length=50, blank=True, default='null', null=True)
    other = models.CharField(max_length=50, blank=True, default='null', null=True)
    is_primary = models.BooleanField(default=True, null=True)
    primary_phone_number = models.CharField(max_length=15, blank=True, default='null', null=True)
    primary_mobile_number = models.CharField(max_length=15, blank=True, default='null', null=True)
    primary_alternate_number = models.CharField(max_length=15, blank=True, default='null', null=True)
    primary_alternate_number = models.CharField(max_length=15, blank=True, default='null', null=True)
    primary_email = models.EmailField(max_length=50, blank=True, default='null', null=True)
    secondary_phone_number = models.CharField(max_length=15, blank=True, default='null', null=True)
    secondary_mobile_number = models.CharField(max_length=15, blank=True, default='null', null=True)
    secondary_alternate_number = models.CharField(max_length=15, blank=True, default='null', null=True)
    secondary_email = models.EmailField(max_length=50, blank=True, default='null', null=True)
    website = models.CharField(max_length=100, blank=True, default='null', null=True)
    books_start_date = models.DateField(blank=True, null=True)
    method = models.CharField(max_length=50, blank=True, default='null', null=True)
    company_type = models.CharField(max_length=50, blank=True, default='null', null=True)
    pan_number = models.CharField(max_length=50, blank=True, default='null', null=True)
    gstin = models.CharField(max_length=50, blank=True, default='null', null=True)
    cin = models.CharField(max_length=50, blank=True, default='null', null=True)
    other_registration_number = models.CharField(max_length=50, blank=True, default='null', null=True)
    password = models.CharField(max_length=50, blank=True, default='null', null=True)
    security_control = models.CharField(max_length=50, blank=True, default='null', null=True)
    audit_feature = models.CharField(max_length=50, blank=True, default='null', null=True)
    logo_image = models.ImageField(upload_to='logo/', height_field=None, width_field=None, max_length=None, blank=True,
                                   default='null', null=True)
    report_basis = models.CharField(max_length=80, blank=True, default='null', null=True)
    company_edit_id = models.CharField(max_length=50, blank=True, default='null', null=True)
    tax_edit_id = models.CharField(max_length=50, blank=True, default='null', null=True)
    separate_payment_address = models.CharField(max_length=50, blank=True, default=False, null=True)
    address_receive_payment = models.TextField(default='null', null=True, blank=True, )
    is_new_company = models.BooleanField(default=False, null=True)
    is_copied_coa = models.BooleanField(default=False, null=True)
    financial_year=models.CharField(max_length=50, blank=True, default=False, null=True)
    invoice_sequence = models.BigIntegerField(default=1)
    country = models.CharField(max_length=50,default="India")
    currency_symbol = models.CharField(max_length=10,default="₹")
    currency = models.CharField(max_length=20,default="inr")
    # latest = models.BooleanField(default=False)

    class Meta:
        db_table = "company"
        verbose_name_plural = 'company'
        ordering= ['-created_date']

    def __str__(self):
        if self.company_name:
            return f"{self.company_name} - {self.financial_year}"

    def get_logo_url(self):
        if self.logo_image:
            return self.logo_image.url
    


class Branch(BaseDateid):
    branch_id = models.UUIDField(primary_key=True, default=uuid.uuid4)
    company_name = models.CharField(max_length=50, blank=True, null=True)
    company_id = models.ForeignKey(Company, on_delete=models.SET_NULL, null=True,related_name='company_branches')
    branch_name = models.CharField(max_length=50, blank=True, null=True)
    address = models.CharField(max_length=200, blank=True, default='null', null=True)
    city = models.CharField(max_length=50, blank=True, default='null', null=True)
    email = models.EmailField(max_length=50, blank=True, default='null', null=True)
    phone = models.CharField(max_length=15, blank=True, default='null', null=True)
    pincode = models.BigIntegerField(default='null', null=True, blank=True)
    primary_contact = models.CharField(max_length=15, blank=True, default='null', null=True)
    state = models.CharField(max_length=50, blank=True, default='null', null=True)
    transaction_series = models.CharField(max_length=100, blank=True, default='null', null=True)
    website = models.CharField(max_length=100, blank=True, default='null', null=True)
    gstin = models.CharField(max_length=50, blank=True, default='null', null=True)

    class Meta:
        verbose_name_plural = 'branch'
        ordering = ['-created_date']

    def __str__(self):
        return f"{self.company_name} => {self.branch_name}"


class FinancialYear(BaseDateid):
    fy_id = models.UUIDField(primary_key=True, default=uuid.uuid4)
    company_id = models.ForeignKey(Company, on_delete=models.SET_NULL, null=True)
    branch_id = models.ForeignKey(Branch, on_delete=models.SET_NULL, null=True)
    financial_start_date = models.DateField(blank=True, null=True)
    financial_end_date = models.DateField(blank=True, null=True)
    is_year_started = models.BooleanField(default=False, null=True)
    is_year_closed = models.BooleanField(default=False, null=True)
    Financial_year_close = models.BooleanField(default=False, null=True)

    class Meta:
        verbose_name_plural = 'Financial Year'




class Company_Year(BaseDateid):
    comp_yearid = models.UUIDField(primary_key=True, default=uuid.uuid4)
    company_id = models.ForeignKey(Company, on_delete=models.SET_NULL, null=True)
    branch_id = models.ForeignKey(Branch, on_delete=models.SET_NULL, null=True)

@receiver(post_save, sender=Branch)
def update_company_name(sender, instance, created, **kwargs):
    if created:
        instance.company_name = instance.company_id.company_name

@receiver(post_save, sender=Company)
def create_main_branch(sender, instance, created, **kwargs):
    if created and instance.is_new_company == True:
        branch = Branch.objects.create(
            company_name=instance.company_name,
            company_id=instance,
            branch_name='Main Branch',
            address=instance.address,
            city=instance.city,
            email=instance.primary_email,
            phone=instance.primary_phone_number,
            pincode=instance.pincode,
            primary_contact=instance.primary_mobile_number,
            state=instance.state,
            website=instance.website,
            gstin=instance.gstin
        )
        user = instance.user
        if user:
            access = user.user_access.all()[0]
            access.branches.add(branch)
