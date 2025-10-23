# Googlesheetstrigger Workflow

## 工作流概述

Automated workflow: Googlesheetstrigger Workflow. This workflow integrates 14 different services: filter, httpRequest, stickyNote, code, googleSheetsTrigger. It contains 53 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `0902_Splitout_Code_Create_Scheduled.json`
- **工作流名称**: Googlesheetstrigger Workflow
- **触发方式**: 自动触发, 定时触发
- **节点数量**: 25 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 工作流结构

- **功能节点**: 25 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 30 个连接

### 节点列表

#### 主要功能节点

1. **Google Sheets Trigger** (`googleSheetsTrigger`)
   - This googleSheetsTrigger node performs automated tasks as part of the workflow.
2. **Apollo Organization Enrichment** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
3. **Create Apollo People Search URL** (`code`)
   - This code node performs automated tasks as part of the workflow.
4. **Loop Over Items (1000 per Batch)** (`splitInBatches`)
   - This splitInBatches node performs automated tasks as part of the workflow.
5. **Apollo Find Decision Makers** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
6. **Add Contacts** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
   - 操作: appendOrUpdate
7. **Apollo Enrich Decision Makers** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
8. **Create Apollo People Enrichment Payload** (`code`)
   - This code node performs automated tasks as part of the workflow.
9. **Enrich Contacts** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
   - 操作: appendOrUpdate
10. **Loop Over Items For Bulk Enrichment (10 per batch)** (`splitInBatches`)
   - This splitInBatches node performs automated tasks as part of the workflow.
11. **Determine Contact's Department** (`noOp`)
   - This openAi node performs automated tasks as part of the workflow.
12. **Apollo Organization Search** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
13. **Add Company Website** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
   - 操作: appendOrUpdate
14. **Approve Company Website** (`slack`)
   - This slack node performs automated tasks as part of the workflow.
   - 操作: sendAndWait
15. **Add Company Details** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
   - 操作: appendOrUpdate
16. **Select Unprocessed Companies** (`filter`)
   - This filter node performs automated tasks as part of the workflow.
17. **Is Domain Already Provided?** (`if`)
   - This if node performs automated tasks as part of the workflow.
18. **Summarize Core Business** (`noOp`)
   - This openAi node performs automated tasks as part of the workflow.
19. **Split Out Batched Decision Maker Response** (`splitOut`)
   - This splitOut node performs automated tasks as part of the workflow.
20. **Split Out Batched Enrichment Response** (`splitOut`)
   - This splitOut node performs automated tasks as part of the workflow.
21. **Send Weekly Report** (`slack`)
   - This slack node performs automated tasks as part of the workflow.
22. **Retrieve Verified Leads** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
23. **Derive Past Week's Lead Gen. Metrics** (`code`)
   - This code node performs automated tasks as part of the workflow.
24. **Weekly Report Trigger** (`scheduleTrigger`)
   - This scheduleTrigger node performs automated tasks as part of the workflow.
25. **Merge Rows Which Now All Contain Domains** (`merge`)
   - This merge node performs automated tasks as part of the workflow.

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

- **创建时间**: 2025-09-29T07:07:53.446352
- **更新时间**: 2025-09-29T07:07:53.446364
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
