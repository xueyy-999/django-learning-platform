# 📡 API 接口测试文档

## ✅ 已完成的接口（老师作业要求）

根据老师的要求，已创建 4 个接口，用于测试不同的参数传递方式。

---

## 🌐 接口列表

### 接口 1：GET 参数（param）

**请求方式**: `GET`  
**接口地址**: `http://127.0.0.1:8000/blog/api/interface1/`  
**参数类型**: URL 参数（Query Parameters）

#### Apifox/Postman 测试步骤：

1. 方法选择：`GET`
2. URL：`http://127.0.0.1:8000/blog/api/interface1/?name=张三&age=20&city=北京`
3. 或在 Params 标签页添加：
   - `name`: `张三`
   - `age`: `20`
   - `city`: `北京`
4. 点击"发送"

#### 返回示例：
```
接收到参数: {'name': '张三', 'age': '20', 'city': '北京'}
```

#### 终端输出：
```
==================================================
接口1 - 接收到的参数:
  name = 张三, 类型: str
  age = 20, 类型: str
  city = 北京, 类型: str
==================================================
```

---

### 接口 2：x-www-form-urlencoded 参数

**请求方式**: `POST`  
**接口地址**: `http://127.0.0.1:8000/blog/api/interface2/`  
**参数类型**: `application/x-www-form-urlencoded`

#### Apifox/Postman 测试步骤：

1. 方法选择：`POST`
2. URL：`http://127.0.0.1:8000/blog/api/interface2/`
3. Body 标签页选择：`x-www-form-urlencoded`
4. 添加参数：
   - `username`: `admin`
   - `password`: `123456`
   - `email`: `admin@example.com`
5. 点击"发送"

#### 返回示例：
```json
{
    "status": "success",
    "message": "接收到 x-www-form-urlencoded 参数",
    "data": {
        "username": "admin",
        "password": "123456",
        "email": "admin@example.com"
    },
    "param_types": {
        "username": "str",
        "password": "str",
        "email": "str"
    }
}
```

#### 终端输出：
```
==================================================
接口2 - 接收到的参数:
  username = admin, 类型: str
  password = 123456, 类型: str
  email = admin@example.com, 类型: str
==================================================
```

---

### 接口 3：form-data 参数

**请求方式**: `POST`  
**接口地址**: `http://127.0.0.1:8000/blog/api/interface3/`  
**参数类型**: `multipart/form-data`

#### Apifox/Postman 测试步骤：

1. 方法选择：`POST`
2. URL：`http://127.0.0.1:8000/blog/api/interface3/`
3. Body 标签页选择：`form-data`
4. 添加参数：
   - `title`: `我的文章`
   - `content`: `这是内容`
   - `author`: `张三`
   - （可选）`file`: 选择一个文件上传
5. 点击"发送"

#### 返回示例：
```json
{
    "status": "success",
    "message": "接收到 form-data 参数",
    "data": {
        "title": "我的文章",
        "content": "这是内容",
        "author": "张三"
    },
    "files": {},
    "param_types": {
        "title": "str",
        "content": "str",
        "author": "str"
    }
}
```

#### 终端输出：
```
==================================================
接口3 - 接收到的参数:
  title = 我的文章, 类型: str
  content = 这是内容, 类型: str
  author = 张三, 类型: str
==================================================
```

---

### 接口 4：JSON 参数

**请求方式**: `POST`  
**接口地址**: `http://127.0.0.1:8000/blog/api/interface4/`  
**参数类型**: `application/json`

#### Apifox/Postman 测试步骤：

1. 方法选择：`POST`
2. URL：`http://127.0.0.1:8000/blog/api/interface4/`
3. Body 标签页选择：`raw` → `JSON`
4. 输入 JSON 数据：
```json
{
    "name": "张三",
    "age": 20,
    "hobbies": ["编程", "阅读", "运动"],
    "is_student": true,
    "score": 95.5
}
```
5. 点击"发送"

#### 返回示例：
```json
{
    "status": "success",
    "message": "接收到 JSON 参数",
    "data": {
        "name": "张三",
        "age": 20,
        "hobbies": ["编程", "阅读", "运动"],
        "is_student": true,
        "score": 95.5
    },
    "data_type": "dict",
    "param_types": {
        "name": "str",
        "age": "int",
        "hobbies": "list",
        "is_student": "bool",
        "score": "float"
    }
}
```

#### 终端输出：
```
==================================================
接口4 - 接收到的参数:
  原始数据: {'name': '张三', 'age': 20, 'hobbies': ['编程', '阅读', '运动'], 'is_student': True, 'score': 95.5}
  数据类型: dict
  name = 张三, 类型: str
  age = 20, 类型: int
  hobbies = ['编程', '阅读', '运动'], 类型: list
  is_student = True, 类型: bool
  score = 95.5, 类型: float
==================================================
```

---

## 📋 接口汇总表

| 接口 | 方法 | 地址 | 参数类型 | 返回类型 |
|------|------|------|---------|---------|
| 接口1 | GET | `/blog/api/interface1/` | URL 参数 | HttpResponse |
| 接口2 | POST | `/blog/api/interface2/` | x-www-form-urlencoded | JSON |
| 接口3 | POST | `/blog/api/interface3/` | form-data | JSON |
| 接口4 | POST | `/blog/api/interface4/` | application/json | JSON |

---

## 🛠️ Apifox/Postman 使用建议

### 1. 创建集合（Collection）

在 Apifox 或 Postman 中创建一个新集合，命名为"Django 接口测试"

### 2. 添加环境变量

设置 `baseUrl` = `http://127.0.0.1:8000`

然后接口地址可以写成：`{{baseUrl}}/blog/api/interface1/`

### 3. 保存请求

每个接口测试成功后，保存到集合中，方便后续使用

### 4. 查看终端输出

每次发送请求后，记得查看 Django 服务器终端的输出，可以看到打印的参数和类型

---

## ✅ 作业完成检查清单

- ✅ 创建一个 django 项目
- ✅ 使用虚拟环境
- ✅ 创建应用（blog）
- ✅ 注册应用（settings 中配置）
- ✅ 创建 url 路由（包含 4 个 API 接口）
- ✅ 创建 view 视图（包含 4 个接口视图）
- ✅ 接口1：接收 param 参数，打印参数，打印参数类型，返回 HttpResponse
- ✅ 接口2：接收 x-www-form-urlencoded 参数，打印参数，打印参数类型，返回 JSON
- ✅ 接口3：接收 form-data 参数，打印参数，打印参数类型，返回 JSON
- ✅ 接口4：接收 json 参数，打印参数，打印参数类型，返回 JSON
- ✅ 启动服务
- ⏳ 使用 apifox 或 postman 模拟发送请求并收取返回值（待你测试）

---

## 🎯 测试建议

1. 先测试接口1（最简单）
2. 然后测试接口2、3、4
3. 每次测试后查看：
   - Apifox/Postman 中的响应结果
   - Django 终端的打印输出
4. 截图保存测试结果

**祝测试顺利！** 🚀

