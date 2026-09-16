# X1AM01B.github.io

个人主页，部署在 GitHub Pages，自定义域名 **3232132.xyz**。

## 页面

| 路径 | 说明 |
|---|---|
| `/`（`index.html`） | **登录页**。纯静态门禁，校验通过后进入个人空间 |
| `/home.html` | 个人空间门户，列出项目入口（原主页内容，已迁到这里） |

## 登录凭据

| 项 | 值 |
|---|---|
| 用户名 | `x1am01b` |
| 初始密码 | `rTSDbineedYyaP` |

> **建议尽快改掉初始密码**——默认密码写在本文件里，而仓库是公开的。

### 修改密码

```bash
# 1) 生成新哈希（用户名与密码各算一次）
python3 tools/hash-password.py "你的新用户名"
python3 tools/hash-password.py "你的新密码"

# 2) 把两个 HASH 分别贴进 index.html 的 CONFIG.USER_HASH / CONFIG.PASS_HASH
```

页面里的实现是 **PBKDF2-HMAC-SHA256**（salt 16 字节、迭代 210000 次、输出 32 字节 hex），
`tools/hash-password.py` 与页面内 WebCrypto 的计算结果**已实测一致**；密码不明文存储。

## ⚠️ 关于这个登录页的安全性（务必知悉）

这是 GitHub Pages 上的**纯静态页面**，没有服务端。因此：

- **它挡不住有意访问的人。** 仓库公开，`home.html` 也可被直接打开；
  `index.html` 里的哈希任何人都能看到并离线暴力破解（所以请用足够强的密码）。
- **它的作用是"门面"而非"门锁"**：让访客看到的是一个入口页，让"登录 → 进入个人空间"的动线完整，
  顺带挡住随手点进来的人。

**如果确实需要保护内容**，正确做法是把需要保护的资源放到自己的服务器上做服务端鉴权
（例如 x1am01b 上的 FastAPI 加一套会话 / Token），静态页只负责提交凭据。
需要的话可以按这个方向改造。

## 本地预览

```bash
python3 -m http.server 8080
# 打开 http://localhost:8080/
```

必须用 `localhost` 或 HTTPS：`crypto.subtle`（WebCrypto）只在安全上下文可用，
用 `http://<内网IP>:8080` 打开会提示「当前环境不支持安全校验」。

## 部署

推送到 `main` 分支即自动发布（GitHub Pages）：

```bash
git add -A && git commit -m "..." && git push
```
