# [n8n] YouTube Channel Advanced RSS Feeds Generator

## 工作流概述

Production-ready workflow: [n8n] YouTube Channel Advanced RSS Feeds Generator. This workflow has been optimized for production use with comprehensive error handling, security, and documentation.

## 基本信息

- **文件名**: `0482_Code_Respondtowebhook_Automation_Webhook.json`
- **工作流名称**: [n8n] YouTube Channel Advanced RSS Feeds Generator
- **触发方式**: 自动触发, Webhook触发
- **节点数量**: 18 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 工作流结构

- **功能节点**: 18 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 0 个连接

### 节点列表

#### 主要功能节点

1. **n8n Form Trigger** (`formTrigger`)
2. **Get Channel ID** (`httpRequest`)
   - 3rd party API request
3. **Set XML URL** (`set`)
   - 🤖Generate XML Feed URL
4. **Set Channel Username** (`set`)
5. **Set XML Feed URL** (`set`)
   - 🤖Generate XML Feed URL
6. **Set Video ID** (`set`)
7. **Get Video ID Channel ID** (`httpRequest`)
   - 3rd party API request
8. **Set XML Feed** (`set`)
   - 🤖Generate XML Feed URL
9. **Get Temporary Token** (`httpRequest`)
   - 3rd party API request
10. **GTT** (`httpRequest`)
   - 3rd party API request
11. **Aggregate** (`aggregate`)
   - 🤖Combine results in one
12. **Youtube Channel Videos RSS Formats** (`set`)
   - RSS Feed for channel Posts
13. **Youtube Channel Community RSS Formats** (`set`)
   - RSS Feed for channel Posts
14. **Respond to Webhook** (`respondToWebhook`)
   - Reply to the webhook request with table
15. **Switch** (`switch`)
16. **Validation Code** (`code`)
   - 🤓Validate the YouTube input
17. **Format response as HTML Table** (`code`)
18. **Merga Data of Youtube & Community RSS** (`merge`)

## 工作流配置

- **时区**: UTC
- **执行超时**: 3600秒
- **失败重试**: ✅ 启用
  - 重试次数: 3

## 使用说明

### 前置要求

1. 确保已安装 n8n 工作流自动化工具
2. 配置所需的集成服务凭证
3. 检查并更新工作流中的环境变量

### 配置步骤

1. **导入工作流**: 将此 JSON 文件导入到 n8n 中
2. **配置凭证**: 为所有集成节点配置相应的 API 凭证
3. **测试执行**: 在测试模式下运行工作流，验证各节点功能
4. **激活工作流**: 确认无误后激活工作流投入使用

### 注意事项

- 请确保所有 API 凭证已正确配置
- 建议先在测试环境中验证工作流
- 定期检查工作流执行日志，及时发现问题
- 根据实际需求调整节点参数和连接逻辑

## 元数据

- **创建时间**: 2025-09-29T07:07:42.512662
- **更新时间**: 2025-09-29T07:07:42.512676
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
