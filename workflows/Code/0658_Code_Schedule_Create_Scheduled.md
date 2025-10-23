# Scheduletrigger Workflow

## 工作流概述

Automated workflow: Scheduletrigger Workflow. This workflow integrates 18 different services: filter, formTrigger, stickyNote, airtable, code. It contains 33 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `0658_Code_Schedule_Create_Scheduled.json`
- **工作流名称**: Scheduletrigger Workflow
- **触发方式**: 定时触发, 自动触发, 自动触发, 自动触发
- **节点数量**: 24 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **Airtable**
- **Gmail**
- **No Op**

## 工作流结构

- **功能节点**: 24 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 1 个连接

### 节点列表

#### 主要功能节点

1. **Schedule Trigger** (`scheduleTrigger`)
   - This scheduleTrigger node performs automated tasks as part of the workflow.
2. **Search daily** (`airtable`)
   - This airtable node performs automated tasks as part of the workflow.
   - 操作: search
3. **Search weekly** (`airtable`)
   - This airtable node performs automated tasks as part of the workflow.
   - 操作: search
4. **confirmation email1** (`gmail`)
   - This gmail node performs automated tasks as part of the workflow.
5. **Execute Workflow** (`executeWorkflow`)
   - This executeWorkflow node performs automated tasks as part of the workflow.
6. **Create Event** (`set`)
   - This set node performs automated tasks as part of the workflow.
7. **Execute Workflow Trigger** (`executeWorkflowTrigger`)
   - This executeWorkflowTrigger node performs automated tasks as part of the workflow.
8. **Unsubscribe Form** (`formTrigger`)
   - This formTrigger node performs automated tasks as part of the workflow.
9. **Set Email Vars** (`set`)
   - This set node performs automated tasks as part of the workflow.
10. **Log Last Sent** (`airtable`)
   - This airtable node performs automated tasks as part of the workflow.
   - 操作: update
11. **Search surprise** (`airtable`)
   - This airtable node performs automated tasks as part of the workflow.
   - 操作: search
12. **Should Send = True** (`filter`)
   - This filter node performs automated tasks as part of the workflow.
13. **Should Send?** (`code`)
   - This code node performs automated tasks as part of the workflow.
14. **Create Subscriber** (`airtable`)
   - This airtable node performs automated tasks as part of the workflow.
   - 操作: upsert
15. **Update Subscriber** (`airtable`)
   - This airtable node performs automated tasks as part of the workflow.
   - 操作: update
16. **Subscribe Form** (`formTrigger`)
   - This formTrigger node performs automated tasks as part of the workflow.
17. **Execution Data** (`executionData`)
   - This executionData node performs automated tasks as part of the workflow.
18. **Window Buffer Memory** (`noOp`)
   - This memoryBufferWindow node performs automated tasks as part of the workflow.
19. **Wikipedia** (`noOp`)
   - This toolWikipedia node performs automated tasks as part of the workflow.
20. **Content Generation Agent** (`noOp`)
   - This agent node performs automated tasks as part of the workflow.
21. **Groq Chat Model** (`noOp`)
   - This lmChatGroq node performs automated tasks as part of the workflow.
22. **Generate Image** (`noOp`)
   - This openAi node performs automated tasks as part of the workflow.
   - 资源: image
23. **Resize Image** (`editImage`)
   - This editImage node performs automated tasks as part of the workflow.
   - 操作: resize
24. **Send Message** (`gmail`)
   - This gmail node performs automated tasks as part of the workflow.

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

- **创建时间**: 2025-09-29T07:07:42.705959
- **更新时间**: 2025-09-29T07:07:42.705974
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
