from rest_framework.permissions import BasePermission
from company.models import Company,Branch
import json

class CustomPermission(BasePermission):
    message = 'User is not owner of company'
    # def sub_user_access(self,user,request):
    #     if request
    def has_permission(self, request, view):
        # print(request.data)
        if request.path.startswith('/registration/'):
            return True
        print(request.user)
        user = request.user
        if user.role == 'admin' and request.path.startswith('/subuser/'):
            return True
        if user.role != 'admin' and request.path.startswith('/subuser/'):
            return False
        if user.role != 'admin':
            access = user.user_access.all()
            if access:
                access = access[0]
            else:
                self.message = "No Access Found"
                return False
            user = user.sub_users.all()[0]

        if user and user.is_authenticated:
            if not user.subscribe.get_plan_subscribe():
                self.message = 'User Payment is not paid'
                return False

            if request.method == 'GET':
                company_id = view.kwargs.get('comp_id',view.kwargs.get('company_id'))
                branch_id = view.kwargs.get('branch_id', view.kwargs.get('branch_id'))

                if company_id:
                    try:
                        comp = Company.objects.get(company_id=company_id)
                        if comp.user == user:
                            if request.path.startswith('/company/') or request.path.startswith('/coa/') or request.path.startswith('/report/'):
                                return True
                            if branch_id:
                                return user.user_access.all()[0].branches.filter(branch_id=branch_id)
                            else:
                                return False

                        else:
                            # self.message = 'You are not owner'
                            return False
                    except:
                        pass
                else:
                    return True
            if request.method in ['POST','PUT']:

                company_id = None
                try:
                    data = request.data['data']
                    data = json.loads(data)
                    company_id = data.get('company_id')
                    branch_id = data.get('branch_id')
                except:
                    company_id = request.data.get('company_id')
                    branch_id = request.data.get('branch_id')

                if request.path.startswith('/company/') and request.user.role == "admin":
                    if request.method in ["PUT","POST"]:
                        return True
                print(company_id)
                try:
                    comp = Company.objects.get(company_id=company_id)

                    if comp.user == user:
                        if branch_id:
                            return user.user_access.all()[0].branches.filter(branch_id=branch_id).exists()
                    else:
                        return False
                except:
                    pass
        else:
            self.message = 'User is not Authenticated'
            return False


class SubUserPermission(BasePermission):
    pass