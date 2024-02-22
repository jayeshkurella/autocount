from rest_framework.permissions import BasePermission
from company.models import Company
class CustomPermission(BasePermission):
    message = 'User is not owner of company'
    def has_permission(self, request, view):
        if request.path.startswith('/registration/'):
            return True
        user = request.user
        if not user.subscribe.get_plan_subscribe():
            self.message = 'User Payment is not paid'
            return False
        if user and user.is_authenticated  and request.method == 'GET':
            company_id = view.kwargs.get('comp_id')
            try:
                comp = Company.objects.get(company_id=company_id)
                if comp.user == user:
                    return True
                else:
                    # self.message = 'You are not owner'
                    return False
            except:
                pass
        if user and user.is_authenticated and request.method in ['POST','PUT']:
            company_id = request.data.get('company_id')
            try:
                comp = Company.objects.get(company_id=company_id)
                if comp.user == user:
                    return True
                else:
                    return False
            except:
                pass
        return False


