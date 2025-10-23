# Find Top Keywords

## 工作流概述

Automated workflow: Find Top Keywords. This workflow integrates 11 different services: stickyNote, httpRequest, filter, code, scheduleTrigger. It contains 51 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `1642_Splitout_Code_Automation_Webhook.json`
- **工作流名称**: Find Top Keywords
- **触发方式**: 手动触发, 定时触发
- **节点数量**: 28 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **Http Request**
- **Noco Db**

## 工作流结构

- **功能节点**: 28 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 72 个连接

### 节点列表

#### 主要功能节点

1. **When clicking ‘Test workflow’** (`manualTrigger`)
   - This manualTrigger node performs automated tasks as part of the workflow.
2. **Schedule Trigger** (`scheduleTrigger`)
   - This scheduleTrigger node performs automated tasks as part of the workflow.
3. **Gen Time** (`code`)
   - This code node performs automated tasks as part of the workflow.
4. **NocoDB** (`nocoDb`)
   - This nocoDb node performs automated tasks as part of the workflow.
   - 操作: getAll
5. **Second Order Google Autocomplete Keywords** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
6. **Google Search Volume** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
7. **Split Out Google Search** (`splitOut`)
   - This splitOut node performs automated tasks as part of the workflow.
8. **YouTube Search Volume** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
9. **Second Order YouTube Autocomplete Keywords** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
10. **Split Out YT Search** (`splitOut`)
   - This splitOut node performs automated tasks as part of the workflow.
11. **Google Filter** (`filter`)
   - This filter node performs automated tasks as part of the workflow.
12. **YT Filter** (`filter`)
   - This filter node performs automated tasks as part of the workflow.
13. **Add Second Tier YT Keyword Data** (`nocoDb`)
   - This nocoDb node performs automated tasks as part of the workflow.
   - 操作: create
14. **Add Second Tier G Keyword Data** (`nocoDb`)
   - This nocoDb node performs automated tasks as part of the workflow.
   - 操作: create
15. **Format G Data** (`code`)
   - This code node performs automated tasks as part of the workflow.
16. **Format YT Data** (`code`)
   - This code node performs automated tasks as part of the workflow.
17. **Bulk Import G Monthly Search Volume** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
18. **Bulk Import YT Monthly Search Volume** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
19. **Is Google Keyword Available** (`if`)
   - This if node performs automated tasks as part of the workflow.
20. **Is YT Keyword Avaliable** (`if`)
   - This if node performs automated tasks as part of the workflow.
21. **Check for Google Keyword** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
22. **Check for YT Keyword** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
23. **Loop Over YT Keywords** (`splitInBatches`)
   - This splitInBatches node performs automated tasks as part of the workflow.
24. **Update Second Tier G Keyword Data** (`nocoDb`)
   - This nocoDb node performs automated tasks as part of the workflow.
   - 操作: update
25. **Update Second Tier YT Keyword Data** (`nocoDb`)
   - This nocoDb node performs automated tasks as part of the workflow.
   - 操作: update
26. **Loop Over Google Keywords** (`splitInBatches`)
   - This splitInBatches node performs automated tasks as part of the workflow.
27. **Combine G Keywords and Filter** (`code`)
   - This code node performs automated tasks as part of the workflow.
28. **Combine YT Keywords and Filter** (`code`)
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

- **创建时间**: 2025-09-29T07:07:54.228094
- **更新时间**: 2025-09-29T07:07:54.228105
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
