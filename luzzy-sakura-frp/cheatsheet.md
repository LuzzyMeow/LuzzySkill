# 速查表

## 凭据
```text
SakuraFrp 访问密钥：面板 → 用户中心 → 访问密钥（Token）
隧道 ID：面板 → 隧道列表
Magpie gateway key：magpie gateway-key issue / add
```
## frpc
```bash
# 单隧道
frpc -f "$NATFRP_TOKEN:$TUNNEL_ID"

# 多隧道（同一节点）
frpc -f "$NATFRP_TOKEN:$TUNNEL_ID_1,$TUNNEL_ID_2"

# 环境变量方式
export NATFRP_TOKEN='...'
export NATFRP_TARGET='12345,67890'
frpc

# 查看版本
frpc -v
frpc -V
```
```powershell
# Windows：使用实际下载的 exe 文件名
.\frpc_windows_amd64.exe -f "$env:NATFRP_TOKEN:$env:TUNNEL_ID"
```
## systemd
```ini
# /etc/systemd/system/frpc@.service
[Unit]
Description=SakuraFrp Service
After=network.target

[Service]
Type=idle
Restart=on-failure
RestartSec=60s
ExecStart=/usr/local/bin/frpc -f %i
WorkingDirectory=/usr/local/etc/natfrp

[Install]
WantedBy=multi-user.target
```
```bash
sudo systemctl daemon-reload
sudo systemctl enable --now 'frpc@<TOKEN>:<TUNNEL_ID>'
systemctl status 'frpc@<TOKEN>:<TUNNEL_ID>'
journalctl -u 'frpc@<TOKEN>:<TUNNEL_ID>' -f
systemctl list-units 'frpc@*'
```
## 公网 HTTP 检查
```bash
# 无 key 应该被应用层拒绝（不是连接失败）
curl -i 'https://<subdomain>.nyat.app:<remote-port>/v1/models'

# 带 key 应该成功
curl -fsS 'https://<subdomain>.nyat.app:<remote-port>/v1/models' \
  -H "Authorization: Bearer $MAGPIE_PUBLIC_KEY"
```
## Magpie
```bash
# 识别服务
curl -s http://127.0.0.1:3425/api/hello

# 列出模型
curl -s http://127.0.0.1:3425/v1/models \
  -H "Authorization: Bearer $MAGPIE_LOCAL_KEY"

# 只读 key 不能推理；推理要 access full
# 建议：admin off + models/accounts/预算限制
```
## SakuraFrp OpenAPI
```bash
curl -sS https://api.natfrp.com/v4/user/info \
  -H "Authorization: Bearer $NATFRP_TOKEN"

curl -sS https://api.natfrp.com/v4/tunnels \
  -H "Authorization: Bearer $NATFRP_TOKEN"

curl -sS -X POST https://api.natfrp.com/v4/tunnels \
  -H "Authorization: Bearer $NATFRP_TOKEN" \
  -H 'Content-Type: application/x-www-form-urlencoded' \
  --data-urlencode 'name=my-api' \
  --data-urlencode 'type=tcp' \
  --data-urlencode 'node=<NODE_ID>' \
  --data-urlencode 'local_ip=<LAN_IP>' \
  --data-urlencode 'local_port=3425' \
  --data-urlencode 'remote=<REMOTE_PORT>'
```
## 常见错误

| 现象 | 先检查 |
| --- | --- |
| `401 no API key was sent`（Magpie） | 请求是否从非回环地址进入；是否带 `Authorization: Bearer` |
| `401` 但 key 看起来正确 | key 是否启用、过期、被限制；是否复制了 `lanKey` 而非专用 key |
| `502 Bad Gateway` | 本地 IP/端口是否可达；服务是否只监听回环；防火墙 |
| 证书错误 | 域名绑定、自动 HTTPS、frpc 重启、证书工作目录 |
| `The plain HTTP request was sent to HTTPS port` | 本地服务已是 HTTPS，关闭自动 HTTPS |
| 域名打不开 | `nyat.app` HSTS 必须 HTTPS；DNS/绑定是否生效；端口是否正确 |
| 隧道重复/冲突 | `systemctl list-units 'frpc@*'`；是否同时开了启动器和手写 frpc |
| 访问认证总是跳登录页 | 浏览器完成授权；或对 API 关闭访问认证，改用应用层 key |
