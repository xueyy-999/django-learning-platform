"""
API 接口视图 - 用于老师的作业要求
"""
from django.http import HttpResponse, JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json


def interface1_param(request):
    """
    接口1: 接收 param 参数（GET 参数）
    访问方式: /blog/api/interface1/?name=张三&age=20
    """
    # 获取 GET 参数
    params = request.GET.dict()
    
    # 打印参数
    print("=" * 50)
    print("接口1 - 接收到的参数:")
    for key, value in params.items():
        print(f"  {key} = {value}, 类型: {type(value).__name__}")
    print("=" * 50)
    
    # 返回 HttpResponse
    return HttpResponse(f"接收到参数: {params}")


@csrf_exempt
def interface2_form_urlencoded(request):
    """
    接口2: 接收 x-www-form-urlencoded 参数（POST 表单）
    访问方式: POST /blog/api/interface2/
    Content-Type: application/x-www-form-urlencoded
    """
    if request.method == 'POST':
        # 获取 POST 参数
        params = request.POST.dict()
        
        # 打印参数
        print("=" * 50)
        print("接口2 - 接收到的参数:")
        for key, value in params.items():
            print(f"  {key} = {value}, 类型: {type(value).__name__}")
        print("=" * 50)
        
        # 返回 JSON
        return JsonResponse({
            'status': 'success',
            'message': '接收到 x-www-form-urlencoded 参数',
            'data': params,
            'param_types': {k: type(v).__name__ for k, v in params.items()}
        }, json_dumps_params={'ensure_ascii': False})
    
    return JsonResponse({'error': '请使用 POST 方法'}, status=405)


@csrf_exempt
def interface3_form_data(request):
    """
    接口3: 接收 form-data 参数（POST multipart）
    访问方式: POST /blog/api/interface3/
    Content-Type: multipart/form-data
    """
    if request.method == 'POST':
        # 获取 POST 参数（form-data 也通过 request.POST 获取）
        params = request.POST.dict()
        
        # 获取上传的文件（如果有）
        files = {}
        for key in request.FILES:
            file = request.FILES[key]
            files[key] = {
                'filename': file.name,
                'size': file.size,
                'content_type': file.content_type
            }
        
        # 打印参数
        print("=" * 50)
        print("接口3 - 接收到的参数:")
        for key, value in params.items():
            print(f"  {key} = {value}, 类型: {type(value).__name__}")
        if files:
            print("接收到的文件:")
            for key, info in files.items():
                print(f"  {key} = {info}")
        print("=" * 50)
        
        # 返回 JSON
        return JsonResponse({
            'status': 'success',
            'message': '接收到 form-data 参数',
            'data': params,
            'files': files,
            'param_types': {k: type(v).__name__ for k, v in params.items()}
        }, json_dumps_params={'ensure_ascii': False})
    
    return JsonResponse({'error': '请使用 POST 方法'}, status=405)


@csrf_exempt
def interface4_json(request):
    """
    接口4: 接收 JSON 参数
    访问方式: POST /blog/api/interface4/
    Content-Type: application/json
    Body: {"name": "张三", "age": 20}
    """
    if request.method == 'POST':
        try:
            # 解析 JSON 数据
            data = json.loads(request.body)
            
            # 打印参数
            print("=" * 50)
            print("接口4 - 接收到的参数:")
            print(f"  原始数据: {data}")
            print(f"  数据类型: {type(data).__name__}")
            if isinstance(data, dict):
                for key, value in data.items():
                    print(f"  {key} = {value}, 类型: {type(value).__name__}")
            print("=" * 50)
            
            # 返回 JSON
            return JsonResponse({
                'status': 'success',
                'message': '接收到 JSON 参数',
                'data': data,
                'data_type': type(data).__name__,
                'param_types': {k: type(v).__name__ for k, v in data.items()} if isinstance(data, dict) else {}
            }, json_dumps_params={'ensure_ascii': False})
        
        except json.JSONDecodeError:
            return JsonResponse({
                'status': 'error',
                'message': 'JSON 格式错误'
            }, status=400)
    
    return JsonResponse({'error': '请使用 POST 方法'}, status=405)

