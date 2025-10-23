# Googlesheets Workflow

## 工作流概述

Automated workflow: Googlesheets Workflow. This workflow integrates 11 different services: filter, stickyNote, code, scheduleTrigger, set. It contains 34 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `0437_Code_Filter_Create_Scheduled.json`
- **工作流名称**: Googlesheets Workflow
- **触发方式**: 自动触发, 定时触发
- **节点数量**: 25 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **Gmail**
- **Google Sheets**

## 工作流结构

- **功能节点**: 25 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 2 个连接

### 节点列表

#### 主要功能节点

1. **Update last contacted time** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
   - 操作: update
2. **Set message template** (`set`)
   - This set node performs automated tasks as part of the workflow.
3. **Email sequence** (`set`)
   - This set node performs automated tasks as part of the workflow.
4. **Fill message placeholders** (`code`)
   - This code node performs automated tasks as part of the workflow.
5. **Compose message** (`set`)
   - This set node performs automated tasks as part of the workflow.
6. **Get previous message threads** (`gmail`)
   - This gmail node performs automated tasks as part of the workflow.
   - 资源: thread
7. **Get thread details** (`gmail`)
   - This gmail node performs automated tasks as part of the workflow.
   - 操作: get
   - 资源: thread
8. **Classify threads** (`code`)
   - This code node performs automated tasks as part of the workflow.
9. **Next message due?** (`filter`)
   - This filter node performs automated tasks as part of the workflow.
10. **Execute Workflow Trigger** (`executeWorkflowTrigger`)
   - This executeWorkflowTrigger node performs automated tasks as part of the workflow.
11. **Replying?** (`if`)
   - This if node performs automated tasks as part of the workflow.
12. **Send new message** (`gmail`)
   - This gmail node performs automated tasks as part of the workflow.
13. **Call message send sub-workflow** (`executeWorkflow`)
   - This executeWorkflow node performs automated tasks as part of the workflow.
14. **Prepare reply params** (`set`)
   - This set node performs automated tasks as part of the workflow.
15. **Prepare first message params** (`set`)
   - This set node performs automated tasks as part of the workflow.
16. **Call message send sub-workflow1** (`executeWorkflow`)
   - This executeWorkflow node performs automated tasks as part of the workflow.
17. **To email?** (`filter`)
   - This filter node performs automated tasks as part of the workflow.
18. **Decode messages** (`code`)
   - This code node performs automated tasks as part of the workflow.
19. **Decode placeholder values** (`code`)
   - This code node performs automated tasks as part of the workflow.
20. **Package placeholder values** (`code`)
   - This code node performs automated tasks as part of the workflow.
21. **Settings** (`set`)
   - This set node performs automated tasks as part of the workflow.
22. **Reply to message** (`gmail`)
   - This gmail node performs automated tasks as part of the workflow.
   - 操作: reply
23. **Get emails** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
24. **Every hour** (`scheduleTrigger`)
   - This scheduleTrigger node performs automated tasks as part of the workflow.
25. **Don't email on weekends** (`filter`)
   - This filter node performs automated tasks as part of the workflow.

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

- **创建时间**: 2025-09-29T07:07:42.514174
- **更新时间**: 2025-09-29T07:07:42.514194
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
