
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt 
from django.contrib.auth.models import User
import json# ==================== 登录接口 ====================
@csrf_exempt
def login(request):
    if request.method != "POST":
        return JsonResponse({"code": 400, "msg": "仅支持POST"})

    data = json.loads(request.body)
    username = data.get("username")
    password = data.get("password")

    if not all([username, password]):
        return JsonResponse({"code": 400, "msg": "用户名或密码不能为空"})

    try:
        user = User.objects.get(username=username)
    except User.DoesNotExist:
        return JsonResponse({"code": 400, "msg": "用户名或密码错误"})

    if not user.check_password(password):
        return JsonResponse({"code": 400, "msg": "用户名或密码错误"})

    # 登录成功，返回 token + 用户信息
    return JsonResponse({
        "code": 200,
        "token": "login-success-token-" + username,
        "user": {
            "username": user.username,
            "nickname": user.username
        }
    })