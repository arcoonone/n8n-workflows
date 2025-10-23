# Manualtrigger Workflow

## 工作流概述

Automated workflow: Manualtrigger Workflow. This workflow integrates 15 different services: stickyNote, httpRequest, filter, code, splitOut. It contains 58 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `0915_Splitout_Code_Create_Webhook.json`
- **工作流名称**: Manualtrigger Workflow
- **触发方式**: 手动触发, 自动触发
- **节点数量**: 36 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **Gmail**
- **Google Sheets**
- **Http Request**

## 工作流结构

- **功能节点**: 36 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 40 个连接

### 节点列表

#### 主要功能节点

1. **When clicking ‘Test workflow’** (`manualTrigger`)
   - This manualTrigger node performs automated tasks as part of the workflow.
2. **Get list of owners** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
3. **Get list of clients for owner** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
4. **If Node** (`if`)
   - This if node performs automated tasks as part of the workflow.
5. **Edit** (`set`)
   - This set node performs automated tasks as part of the workflow.
6. **Increment Page** (`set`)
   - This set node performs automated tasks as part of the workflow.
7. **Split Out1** (`splitOut`)
   - This splitOut node performs automated tasks as part of the workflow.
8. **Merge al the entries** (`code`)
   - This code node performs automated tasks as part of the workflow.
9. **If linkedin url is empty** (`if`)
   - This if node performs automated tasks as part of the workflow.
10. **if new post** (`if`)
   - This if node performs automated tasks as part of the workflow.
11. **Get list of clients** (`executeWorkflow`)
   - This executeWorkflow node performs automated tasks as part of the workflow.
12. **When Executed by Another Workflow** (`executeWorkflowTrigger`)
   - This executeWorkflowTrigger node performs automated tasks as part of the workflow.
13. **Get last post** (`executeWorkflow`)
   - This executeWorkflow node performs automated tasks as part of the workflow.
14. **Gmail** (`gmail`)
   - This gmail node performs automated tasks as part of the workflow.
15. **Search for user by link** (`httpRequest`)
   - Search by Name and company
16. **Do nothing** (`noOp`)
   - This noOp node performs automated tasks as part of the workflow.
17. **Merge profileURL** (`code`)
   - This code node performs automated tasks as part of the workflow.
18. **Set last_post** (`set`)
   - This set node performs automated tasks as part of the workflow.
19. **Set last_position** (`set`)
   - This set node performs automated tasks as part of the workflow.
20. **if new position** (`if`)
   - This if node performs automated tasks as part of the workflow.
21. **Set data here** (`set`)
   - This set node performs automated tasks as part of the workflow.
22. **Change this for testing** (`filter`)
   - This filter node performs automated tasks as part of the workflow.
23. **Create entry with email** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
   - 操作: appendOrUpdate
24. **Get rows from document** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
25. **Search for user profile by names** (`httpRequest`)
   - Search by Name and company
26. **Profile URL not found?** (`if`)
   - This if node performs automated tasks as part of the workflow.
27. **Set the profile URL** (`set`)
   - This set node performs automated tasks as part of the workflow.
28. **Set the profile URL1** (`set`)
   - This set node performs automated tasks as part of the workflow.
29. **Update last post** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
   - 操作: appendOrUpdate
30. **Updates last position** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
   - 操作: appendOrUpdate
31. **Set post_updated** (`set`)
   - This set node performs automated tasks as part of the workflow.
32. **Set position_updated** (`set`)
   - This set node performs automated tasks as part of the workflow.
33. **Generate the email text** (`code`)
   - This code node performs automated tasks as part of the workflow.
34. **Merge on email** (`merge`)
   - This merge node performs automated tasks as part of the workflow.
35. **Split Out owners** (`splitOut`)
   - This splitOut node performs automated tasks as part of the workflow.
36. **Get current owner** (`filter`)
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

- **创建时间**: 2025-09-29T07:07:53.496678
- **更新时间**: 2025-09-29T07:07:53.496692
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
