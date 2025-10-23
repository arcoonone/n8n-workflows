# Google Maps Email Scraper Template

## 工作流概述

Automated workflow: Google Maps Email Scraper Template. This workflow integrates 14 different services: filter, httpRequest, stickyNote, wait, code. It contains 31 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `0639_Wait_Splitout_Send_Webhook.json`
- **工作流名称**: Google Maps Email Scraper Template
- **触发方式**: 自动触发, 手动触发
- **节点数量**: 18 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 工作流结构

- **功能节点**: 18 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 11 个连接

### 节点列表

#### 主要功能节点

1. **Remove Duplicate URLs** (`removeDuplicates`)
   - This removeDuplicates node performs automated tasks as part of the workflow.
2. **Loop over queries** (`splitInBatches`)
   - This splitInBatches node performs automated tasks as part of the workflow.
3. **Search Google Maps with query** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
4. **Scrape URLs from results** (`code`)
   - This code node performs automated tasks as part of the workflow.
5. **Filter irrelevant URLs** (`filter`)
   - This filter node performs automated tasks as part of the workflow.
6. **Request web page for URL** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
7. **Loop over URLs** (`splitInBatches`)
   - This splitInBatches node performs automated tasks as part of the workflow.
8. **Loop over pages** (`splitInBatches`)
   - This splitInBatches node performs automated tasks as part of the workflow.
9. **Scrape emails from page** (`code`)
   - This code node performs automated tasks as part of the workflow.
10. **Aggregate arrays of emails** (`aggregate`)
   - This aggregate node performs automated tasks as part of the workflow.
11. **Split out into default data structure** (`splitOut`)
   - This splitOut node performs automated tasks as part of the workflow.
12. **Remove duplicate emails** (`removeDuplicates`)
   - This removeDuplicates node performs automated tasks as part of the workflow.
13. **Filter irrelevant emails** (`filter`)
   - This filter node performs automated tasks as part of the workflow.
14. **Save emails to Google Sheet** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
   - 操作: append
15. **Starts scraper workflow** (`executeWorkflowTrigger`)
   - This executeWorkflowTrigger node performs automated tasks as part of the workflow.
16. **Run workflow** (`manualTrigger`)
   - This manualTrigger node performs automated tasks as part of the workflow.
17. **Wait between executions** (`wait`)
   - This wait node performs automated tasks as part of the workflow.
18. **Execute scraper for query** (`executeWorkflow`)
   - This executeWorkflow node performs automated tasks as part of the workflow.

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

- **创建时间**: 2025-09-29T07:07:58.738915
- **更新时间**: 2025-09-29T07:07:58.738975
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
