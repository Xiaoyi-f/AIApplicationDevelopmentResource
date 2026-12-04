# 短链实现方式

## 用户提交网址

## 后端生成唯一短码

## 数据库存储映射

## 访问短链

## 后端响应重定向到目标网址 



# 前端日志框架 Winston

pnpm add winston

pnpm add -D winston-daily-rotate-file

```
// main.js
import { createApp } from 'vue'
import App from './App.vue'
import loggerPlugin from './plugins/logger'

const app = createApp(App)

app.use(loggerPlugin, {
  level: import.meta.env.DEV ? 'debug' : 'info',
  endpoint: import.meta.env.VITE_LOG_ENDPOINT
})

app.mount('#app')


// 组件
<script setup>
import { useLogger } from '@/composables/useLogger'

const log = useLogger({ module: 'OrderList' })

log.info('订单加载完成', { count: 20 })
log.profile('load-orders')
await fetchOrders()
log.profile('load-orders')      // → load-orders {"durationMs":63.2}

try {
  JSON.parse('{bad json}')
} catch (error) {
  log.error('解析失败', error)   // stack 自动单独成字段
}
</script>


// .env 
VITE_LOG_ENDPOINT=/api/logs
VITE_LOG_LEVEL=debug
VITE_LOG_APP=web
VITE_LOG_SAMPLE=0.2
```



# 二维码生成库 qrcode



# Token刷新机制实现 - 避免用户写死自动到期时间



# 邮件协议 - 发送SMTP - 接收POP3/IMAP



# 防止重复请求的业务逻辑务必实现



# 两种路由区别 

## hash 路由：靠地址栏 # 后面的内容，不会发给后端 
## history 路由：正常路径，看起来像真实地址，会发给后端，需要后端配合，要注意不存在的资源访问问题



# 技术选型
1. 前端表现层     框架 / 语言 / UI 库 / 状态 / 路由 / 构建 / 样式方案
2. 接入层         网关 / 反向代理 / CDN / 负载均衡 / 域名与证书
3. 后端应用层     语言版本 / 框架 / ORM / 参数校验 / 鉴权 / 接口文档
4. 数据层         关系库 / 缓存 / 文档库 / 图库 / 搜索引擎 / 对象存储
5. 中间件层       消息队列 / 定时任务 / 分布式锁 / 配置中心 / 注册中心
6. 运行时与部署   进程模型 / 容器 / 编排 / 云主机 / Serverless
7. 可观测性       日志 / 指标 / 链路追踪 / 告警 / 崩溃上报
8. 工程与交付     Git 策略 / 包管理 / 代码规范 / 测试 / CI / CD / 版本号
9. 非功能与成本   安全 / 备份 / 容灾 / 许可协议 / 人力成本 / 迁移成本

