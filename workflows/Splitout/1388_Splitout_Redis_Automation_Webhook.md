# If Workflow

## 工作流概述

Automated workflow: If Workflow. This workflow integrates 17 different services: webhook, stickyNote, formTrigger, agent, splitOut. It contains 45 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `1388_Splitout_Redis_Automation_Webhook.json`
- **工作流名称**: If Workflow
- **触发方式**: 自动触发, Webhook触发, Webhook触发
- **节点数量**: 30 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **Google Sheets**
- **No Op**
- **Redis**

## 工作流结构

- **功能节点**: 30 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 19 个连接

### 节点列表

#### 主要功能节点

1. **Stop Interview?** (`if`)
   - This if node performs automated tasks as part of the workflow.
2. **Generate Row** (`set`)
   - This set node performs automated tasks as part of the workflow.
3. **Generate Row1** (`set`)
   - This set node performs automated tasks as part of the workflow.
4. **Clear For Next Interview** (`noOp`)
   - This memoryManager node performs automated tasks as part of the workflow.
5. **Send Reply To Agent** (`set`)
   - This set node performs automated tasks as part of the workflow.
6. **Start Interview** (`formTrigger`)
   - This formTrigger node performs automated tasks as part of the workflow.
7. **Get Answer** (`form`)
   - This form node performs automated tasks as part of the workflow.
8. **Set Interview Topic** (`set`)
   - This set node performs automated tasks as part of the workflow.
9. **UUID** (`crypto`)
   - This crypto node performs automated tasks as part of the workflow.
10. **Generate Row2** (`set`)
   - This set node performs automated tasks as part of the workflow.
11. **Create Session** (`redis`)
   - This redis node performs automated tasks as part of the workflow.
   - 操作: set
12. **Update Session** (`redis`)
   - This redis node performs automated tasks as part of the workflow.
   - 操作: push
13. **Update Session1** (`redis`)
   - This redis node performs automated tasks as part of the workflow.
   - 操作: push
14. **Update Session2** (`redis`)
   - This redis node performs automated tasks as part of the workflow.
   - 操作: push
15. **Valid Session?** (`if`)
   - This if node performs automated tasks as part of the workflow.
16. **Respond to Webhook** (`respondToWebhook`)
   - This respondToWebhook node performs automated tasks as part of the workflow.
17. **Window Buffer Memory2** (`noOp`)
   - This memoryBufferWindow node performs automated tasks as part of the workflow.
18. **Window Buffer Memory** (`noOp`)
   - This memoryBufferWindow node performs automated tasks as part of the workflow.
19. **Redirect to Completion Screen** (`form`)
   - This form node performs automated tasks as part of the workflow.
   - 操作: completion
20. **Webhook** (`webhook`)
   - This webhook node performs automated tasks as part of the workflow.
21. **404 Not Found** (`html`)
   - This html node performs automated tasks as part of the workflow.
22. **AI Researcher** (`noOp`)
   - This agent node performs automated tasks as part of the workflow.
23. **Parse Response** (`set`)
   - This set node performs automated tasks as part of the workflow.
24. **Groq Chat Model** (`noOp`)
   - This lmChatGroq node performs automated tasks as part of the workflow.
25. **Show Transcript** (`html`)
   - This html node performs automated tasks as part of the workflow.
26. **Save to Google Sheet** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
   - 操作: append
27. **Session to List** (`splitOut`)
   - This splitOut node performs automated tasks as part of the workflow.
28. **Messages To JSON** (`set`)
   - This set node performs automated tasks as part of the workflow.
29. **Query By Session** (`redis`)
   - This redis node performs automated tasks as part of the workflow.
   - 操作: get
30. **Get Session** (`redis`)
   - This redis node performs automated tasks as part of the workflow.
   - 操作: get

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

- **创建时间**: 2025-09-29T07:07:53.896759
- **更新时间**: 2025-09-29T07:07:53.896773
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
