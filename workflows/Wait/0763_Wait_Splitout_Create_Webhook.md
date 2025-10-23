# If Workflow

## 工作流概述

Automated workflow: If Workflow. This workflow integrates 10 different services: stickyNote, httpRequest, wait, splitOut, set. It contains 39 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `0763_Wait_Splitout_Create_Webhook.json`
- **工作流名称**: If Workflow
- **触发方式**: 自动触发
- **节点数量**: 30 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **Http Request**
- **Notion**

## 工作流结构

- **功能节点**: 30 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 9 个连接

### 节点列表

#### 主要功能节点

1. **Check if Competitor Data Found** (`if`)
   - This if node performs automated tasks as part of the workflow.
2. **Check if Integration Data Found** (`if`)
   - This if node performs automated tasks as part of the workflow.
3. **Execute Workflow Trigger** (`executeWorkflowTrigger`)
   - This executeWorkflowTrigger node performs automated tasks as part of the workflow.
4. **Check if objection found** (`if`)
   - This if node performs automated tasks as part of the workflow.
5. **Create Competitors in DB** (`notion`)
   - This notion node performs automated tasks as part of the workflow.
   - 资源: databasePage
6. **Create Integrations** (`notion`)
   - This notion node performs automated tasks as part of the workflow.
   - 资源: databasePage
7. **Update Call with Objection Summary** (`notion`)
   - This notion node performs automated tasks as part of the workflow.
   - 操作: update
   - 资源: databasePage
8. **Check for use cases** (`if`)
   - This if node performs automated tasks as part of the workflow.
9. **Update Notion Call object with AI data** (`notion`)
   - This notion node performs automated tasks as part of the workflow.
   - 操作: update
   - 资源: databasePage
10. **Split Out all objections** (`splitOut`)
   - This splitOut node performs automated tasks as part of the workflow.
11. **Format Tag Data for notion** (`set`)
   - This set node performs automated tasks as part of the workflow.
12. **Bundle all Tags** (`aggregate`)
   - This aggregate node performs automated tasks as part of the workflow.
13. **Add Objection Tag to Notion** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
14. **Wait for rate limiting again** (`wait`)
   - This wait node performs automated tasks as part of the workflow.
15. **Merge Objection Threads** (`set`)
   - This set node performs automated tasks as part of the workflow.
16. **Wait for rate limiting - Integration** (`wait`)
   - This wait node performs automated tasks as part of the workflow.
17. **Split Out Integration data** (`splitOut`)
   - This splitOut node performs automated tasks as part of the workflow.
18. **Bundle Integration Data to 1 object** (`aggregate`)
   - This aggregate node performs automated tasks as part of the workflow.
19. **Merge Integration Thread** (`set`)
   - This set node performs automated tasks as part of the workflow.
20. **Wait for rate limiting - Competitors** (`wait`)
   - This wait node performs automated tasks as part of the workflow.
21. **Wait for rate limiting - Objection** (`wait`)
   - This wait node performs automated tasks as part of the workflow.
22. **Wait for rate limiting - Use Cases** (`wait`)
   - This wait node performs automated tasks as part of the workflow.
23. **Split Out Use Cases** (`splitOut`)
   - This splitOut node performs automated tasks as part of the workflow.
24. **Create Use Cases** (`notion`)
   - This notion node performs automated tasks as part of the workflow.
   - 资源: databasePage
25. **Bundle Use Case Data to 1 object** (`aggregate`)
   - This aggregate node performs automated tasks as part of the workflow.
26. **Bundle Competitor Data to 1 object** (`aggregate`)
   - This aggregate node performs automated tasks as part of the workflow.
27. **Split Out Competitor Data** (`splitOut`)
   - This splitOut node performs automated tasks as part of the workflow.
28. **Get AI Response - Competitors** (`set`)
   - This set node performs automated tasks as part of the workflow.
29. **Merge Competitor Thread** (`set`)
   - This set node performs automated tasks as part of the workflow.
30. **Merge Use Case Thread** (`set`)
   - This set node performs automated tasks as part of the workflow.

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

- **创建时间**: 2025-09-29T07:07:58.786228
- **更新时间**: 2025-09-29T07:07:58.786297
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
