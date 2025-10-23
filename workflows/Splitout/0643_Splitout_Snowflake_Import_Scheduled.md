# Import Productboard Notes, Companies and Features into Snowflake

## 工作流概述

Automated workflow: Import Productboard Notes, Companies and Features into Snowflake. This workflow integrates 9 different services: stickyNote, httpRequest, scheduleTrigger, splitOut, set. It contains 42 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `0643_Splitout_Snowflake_Import_Scheduled.json`
- **工作流名称**: Import Productboard Notes, Companies and Features into Snowflake
- **触发方式**: 定时触发
- **节点数量**: 33 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **Http Request**
- **Slack**
- **Snowflake**

## 工作流结构

- **功能节点**: 33 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 28 个连接

### 节点列表

#### 主要功能节点

1. **Manual mapping feature** (`set`)
   - This set node performs automated tasks as part of the workflow.
2. **get productboard companies** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
3. **Manual mapping companies** (`set`)
   - This set node performs automated tasks as part of the workflow.
4. **get productboard notes** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
5. **Manual mapping notes** (`set`)
   - This set node performs automated tasks as part of the workflow.
6. **Split features** (`splitOut`)
   - This splitOut node performs automated tasks as part of the workflow.
7. **Split companies** (`splitOut`)
   - This splitOut node performs automated tasks as part of the workflow.
8. **Split notes** (`splitOut`)
   - This splitOut node performs automated tasks as part of the workflow.
9. **Split features in notes** (`splitOut`)
   - This splitOut node performs automated tasks as part of the workflow.
10. **Combine Feature ID + Note ID** (`set`)
   - This set node performs automated tasks as part of the workflow.
11. **get productboard features** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
12. **Update Productboard Notes** (`snowflake`)
   - This snowflake node performs automated tasks as part of the workflow.
13. **Empty Table Productboard Notes** (`snowflake`)
   - This snowflake node performs automated tasks as part of the workflow.
   - 操作: executeQuery
14. **[CREATE] PRODUCTBOARD_NOTES** (`snowflake`)
   - This snowflake node performs automated tasks as part of the workflow.
   - 操作: executeQuery
15. **[CREATE] PRODUCTBOARD_COMPANIES** (`snowflake`)
   - This snowflake node performs automated tasks as part of the workflow.
   - 操作: executeQuery
16. **Update Productboard Companies** (`snowflake`)
   - This snowflake node performs automated tasks as part of the workflow.
17. **Manual mapping companies db** (`set`)
   - This set node performs automated tasks as part of the workflow.
18. **Manual mapping notes db** (`set`)
   - This set node performs automated tasks as part of the workflow.
19. **Empty Table Productboard Companies** (`snowflake`)
   - This snowflake node performs automated tasks as part of the workflow.
   - 操作: executeQuery
20. **[CREATE] PRODUCTBOARD_NOTES_FEATURES** (`snowflake`)
   - This snowflake node performs automated tasks as part of the workflow.
   - 操作: executeQuery
21. **Manual mapping feature note IDs db** (`set`)
   - This set node performs automated tasks as part of the workflow.
22. **Update Productboard Note and Feature IDs** (`snowflake`)
   - This snowflake node performs automated tasks as part of the workflow.
23. **Empty Table Productboard Note and Feature IDs** (`snowflake`)
   - This snowflake node performs automated tasks as part of the workflow.
   - 操作: executeQuery
24. **Loop Over Items notes** (`splitInBatches`)
   - This splitInBatches node performs automated tasks as part of the workflow.
25. **Loop Over Items features notes** (`splitInBatches`)
   - This splitInBatches node performs automated tasks as part of the workflow.
26. **[CREATE] PRODUCTBOARD_FEATURES** (`snowflake`)
   - This snowflake node performs automated tasks as part of the workflow.
   - 操作: executeQuery
27. **Empty Table Productboard Features** (`snowflake`)
   - This snowflake node performs automated tasks as part of the workflow.
   - 操作: executeQuery
28. **Loop Over Items features** (`splitInBatches`)
   - This splitInBatches node performs automated tasks as part of the workflow.
29. **Manual mapping features db** (`set`)
   - This set node performs automated tasks as part of the workflow.
30. **Update Productboard Features** (`snowflake`)
   - This snowflake node performs automated tasks as part of the workflow.
31. **Schedule Trigger** (`scheduleTrigger`)
   - This scheduleTrigger node performs automated tasks as part of the workflow.
32. **Slack** (`slack`)
   - This slack node performs automated tasks as part of the workflow.
33. **Count Notes Last 7 days and Unprocessed** (`snowflake`)
   - This snowflake node performs automated tasks as part of the workflow.
   - 操作: executeQuery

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

- **创建时间**: 2025-09-29T07:07:52.913515
- **更新时间**: 2025-09-29T07:07:52.913642
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
