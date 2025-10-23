# Basic PDF Digital Sign Service

## 工作流概述

Automated workflow: Basic PDF Digital Sign Service. This workflow integrates 10 different services: convertToFile, webhook, stickyNote, code, readWriteFile. It contains 49 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `1722_Webhook_Code_Automation_Webhook.json`
- **工作流名称**: Basic PDF Digital Sign Service
- **触发方式**: Webhook触发, Webhook触发, Webhook触发, Webhook触发, Webhook触发
- **节点数量**: 26 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 工作流结构

- **功能节点**: 26 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 52 个连接

### 节点列表

#### 主要功能节点

1. **Validate Key Gen Params** (`code`)
   - This code node performs automated tasks as part of the workflow.
2. **Validate PDF Sign Params** (`code`)
   - This code node performs automated tasks as part of the workflow.
3. **Validate PDF Upload** (`code`)
   - This code node performs automated tasks as part of the workflow.
4. **Validate Key Upload** (`code`)
   - This code node performs automated tasks as part of the workflow.
5. **Generate Keys** (`code`)
   - This code node performs automated tasks as part of the workflow.
6. **Sign PDF** (`code`)
   - This code node performs automated tasks as part of the workflow.
7. **Prepare Success Response** (`set`)
   - This set node performs automated tasks as part of the workflow.
8. **Switch Operation** (`switch`)
   - This switch node performs automated tasks as part of the workflow.
9. **Switch Upload Type** (`switch`)
   - This switch node performs automated tasks as part of the workflow.
10. **Prepare input params** (`set`)
   - This set node performs automated tasks as part of the workflow.
11. **set file path** (`set`)
   - This set node performs automated tasks as part of the workflow.
12. **Convert PDF to File** (`convertToFile`)
   - This convertToFile node performs automated tasks as part of the workflow.
   - 操作: toBinary
13. **Write PDF File to Disk** (`readWriteFile`)
   - This readWriteFile node performs automated tasks as part of the workflow.
   - 操作: write
14. **Read PDF File from Disk** (`readWriteFile`)
   - This readWriteFile node performs automated tasks as part of the workflow.
15. **Convert PFX to File** (`convertToFile`)
   - This convertToFile node performs automated tasks as part of the workflow.
   - 操作: toBinary
16. **Write PFX File to Disk** (`readWriteFile`)
   - This readWriteFile node performs automated tasks as part of the workflow.
   - 操作: write
17. **Read PFX File from Disk** (`readWriteFile`)
   - This readWriteFile node performs automated tasks as part of the workflow.
18. **Check PDF file is OK** (`set`)
   - This set node performs automated tasks as part of the workflow.
19. **Check PFX file is OK** (`set`)
   - This set node performs automated tasks as part of the workflow.
20. **check success** (`if`)
   - This if node performs automated tasks as part of the workflow.
21. **set downlowd file info** (`set`)
   - This set node performs automated tasks as part of the workflow.
22. **Read download file from Disk** (`readWriteFile`)
   - This readWriteFile node performs automated tasks as part of the workflow.
23. **API POST Endpoint** (`webhook`)
   - This webhook node performs automated tasks as part of the workflow.
24. **API GET Endpoint** (`webhook`)
   - This webhook node performs automated tasks as part of the workflow.
25. **POST Success Response** (`respondToWebhook`)
   - This respondToWebhook node performs automated tasks as part of the workflow.
26. **GET Respond to Webhook** (`respondToWebhook`)
   - This respondToWebhook node performs automated tasks as part of the workflow.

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

- **创建时间**: 2025-09-29T07:08:01.364934
- **更新时间**: 2025-09-29T07:08:01.365002
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
