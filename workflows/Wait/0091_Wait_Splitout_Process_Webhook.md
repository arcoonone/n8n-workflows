# ↔️ Airtable Batch Processing

## 工作流概述

Automated workflow: ↔️ Airtable Batch Processing. This workflow integrates 16 different services: stickyNote, httpRequest, wait, code, splitOut. It contains 41 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `0091_Wait_Splitout_Process_Webhook.json`
- **工作流名称**: ↔️ Airtable Batch Processing
- **触发方式**: 手动触发, 自动触发
- **节点数量**: 29 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **Http Request**

## 工作流结构

- **功能节点**: 29 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 27 个连接

### 节点列表

#### 主要功能节点

1. **upsert** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
2. **random data** (`debugHelper`)
   - This debugHelper node performs automated tasks as part of the workflow.
3. **When clicking ‘Test workflow’** (`manualTrigger`)
   - This manualTrigger node performs automated tasks as part of the workflow.
4. **Split Out** (`splitOut`)
   - This splitOut node performs automated tasks as part of the workflow.
5. **batch 10** (`splitInBatches`)
   - This splitInBatches node performs automated tasks as part of the workflow.
6. **Airtable Subprocess** (`executeWorkflowTrigger`)
   - This executeWorkflowTrigger node performs automated tasks as part of the workflow.
7. **Switch** (`switch`)
   - This switch node performs automated tasks as part of the workflow.
8. **insert** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
9. **rate limit?** (`if`)
   - This if node performs automated tasks as part of the workflow.
10. **Wait 0.2s to prevent rate limits** (`wait`)
   - This wait node performs automated tasks as part of the workflow.
11. **retry request** (`merge`)
   - This merge node performs automated tasks as part of the workflow.
12. **rate limit?1** (`if`)
   - This if node performs automated tasks as part of the workflow.
13. **retry request1** (`merge`)
   - This merge node performs automated tasks as part of the workflow.
14. **rate limit?2** (`if`)
   - This if node performs automated tasks as part of the workflow.
15. **retry request2** (`merge`)
   - This merge node performs automated tasks as part of the workflow.
16. **Aggregate3** (`aggregate`)
   - This aggregate node performs automated tasks as part of the workflow.
17. **Edit Fields4** (`set`)
   - This set node performs automated tasks as part of the workflow.
18. **Aggregate2** (`aggregate`)
   - This aggregate node performs automated tasks as part of the workflow.
19. **Edit Fields2** (`set`)
   - This set node performs automated tasks as part of the workflow.
20. **Aggregate1** (`aggregate`)
   - This aggregate node performs automated tasks as part of the workflow.
21. **Edit Fields1** (`set`)
   - This set node performs automated tasks as part of the workflow.
22. **update** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
23. **Airtable Batch** (`executeWorkflow`)
   - This executeWorkflow node performs automated tasks as part of the workflow.
24. **Set Fields** (`set`)
   - This set node performs automated tasks as part of the workflow.
25. **Aggregate** (`aggregate`)
   - This aggregate node performs automated tasks as part of the workflow.
26. **Wait 5s2** (`wait`)
   - This wait node performs automated tasks as part of the workflow.
27. **Wait 5s** (`wait`)
   - This wait node performs automated tasks as part of the workflow.
28. **Wait 5s1** (`wait`)
   - This wait node performs automated tasks as part of the workflow.
29. **return merged output** (`code`)
   - This code node performs automated tasks as part of the workflow.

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

- **创建时间**: 2025-09-29T07:07:58.303121
- **更新时间**: 2025-09-29T07:07:58.303153
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
