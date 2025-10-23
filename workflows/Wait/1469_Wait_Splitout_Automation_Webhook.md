# Content to 9:16 Aspect Image Generator v1

## 工作流概述

Automated workflow: Content to 9:16 Aspect Image Generator v1. This workflow integrates 14 different services: stickyNote, filter, httpRequest, wait, airtable. It contains 52 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `1469_Wait_Splitout_Automation_Webhook.json`
- **工作流名称**: Content to 9:16 Aspect Image Generator v1
- **触发方式**: 手动触发
- **节点数量**: 27 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **Airtable**
- **Http Request**
- **No Op**

## 工作流结构

- **功能节点**: 27 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 55 个连接

### 节点列表

#### 主要功能节点

1. **When clicking ‘Test workflow’** (`manualTrigger`)
   - This manualTrigger node performs automated tasks as part of the workflow.
2. **Set Guidelines** (`set`)
   - This set node performs automated tasks as part of the workflow.
3. **Get Brand Guidelines** (`airtable`)
   - This airtable node performs automated tasks as part of the workflow.
   - 操作: search
4. **Get SEO Keywords** (`airtable`)
   - This airtable node performs automated tasks as part of the workflow.
   - 操作: search
5. **Remove Duplicates** (`removeDuplicates`)
   - This removeDuplicates node performs automated tasks as part of the workflow.
6. **Keyword Filter** (`filter`)
   - This filter node performs automated tasks as part of the workflow.
7. **Get Content** (`airtable`)
   - This airtable node performs automated tasks as part of the workflow.
8. **Split Out Content** (`splitOut`)
   - This splitOut node performs automated tasks as part of the workflow.
9. **Split Out Keywords** (`splitOut`)
   - This splitOut node performs automated tasks as part of the workflow.
10. **Limit** (`limit`)
   - This limit node performs automated tasks as part of the workflow.
11. **Script Prep** (`noOp`)
   - This openAi node performs automated tasks as part of the workflow.
12. **Split Out Scenes** (`splitOut`)
   - This splitOut node performs automated tasks as part of the workflow.
13. **Split Out TN Prompt** (`splitOut`)
   - This splitOut node performs automated tasks as part of the workflow.
14. **Leo - Improve Prompt1** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
15. **Leo - Get imageId1** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
16. **Prompt Settings** (`set`)
   - This set node performs automated tasks as part of the workflow.
17. **Leo - Generate Image1** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
18. **Wait 30 Seconds** (`wait`)
   - This wait node performs automated tasks as part of the workflow.
19. **Leo - Improve Prompt** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
20. **Leo - Get imageId** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
21. **Prompt Settings1** (`set`)
   - This set node performs automated tasks as part of the workflow.
22. **Leo - Generate Image** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
23. **Wait 30 Seconds1** (`wait`)
   - This wait node performs automated tasks as part of the workflow.
24. **Loop Over Items** (`splitInBatches`)
   - This splitInBatches node performs automated tasks as part of the workflow.
25. **Add Asset Info** (`airtable`)
   - This airtable node performs automated tasks as part of the workflow.
   - 操作: create
26. **Add Asset Info1** (`airtable`)
   - This airtable node performs automated tasks as part of the workflow.
   - 操作: create
27. **Wikipedia** (`noOp`)
   - This toolWikipedia node performs automated tasks as part of the workflow.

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

- **创建时间**: 2025-09-29T07:07:59.329364
- **更新时间**: 2025-09-29T07:07:59.329381
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
