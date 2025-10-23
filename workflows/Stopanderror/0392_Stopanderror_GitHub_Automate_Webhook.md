# [n8n] Advanced URL Parsing and Shortening Workflow - Switchy.io Integration

## 工作流概述

Automated workflow: [n8n] Advanced URL Parsing and Shortening Workflow - Switchy.io Integration. This workflow processes data and performs automated tasks.

## 基本信息

- **文件名**: `0392_Stopanderror_GitHub_Automate_Webhook.json`
- **工作流名称**: [n8n] Advanced URL Parsing and Shortening Workflow - Switchy.io Integration
- **触发方式**: 自动触发, Webhook触发
- **节点数量**: 45 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 工作流结构

- **功能节点**: 45 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 105 个连接

### 节点列表

#### 主要功能节点

1. **Split In Batches** (`splitInBatches`)
   - This splitInBatches node performs automated tasks as part of the workflow.
2. **Get Headers** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
3. **OpenGraph API** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
4. **Meta tags Scraper - dub.sh** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
5. **IF OpenGraph invaild** (`if`)
   - This if node performs automated tasks as part of the workflow.
6. **Parse headers** (`html`)
   - This html node performs automated tasks as part of the workflow.
   - 操作: extractHtmlContent
7. **If - Enable ScreenShots (yes to enable)** (`if`)
   - This if node performs automated tasks as part of the workflow.
8. **API Auth** (`set`)
   - This set node performs automated tasks as part of the workflow.
9. **Method 1 - META** (`set`)
   - This set node performs automated tasks as part of the workflow.
10. **Convert to File** (`convertToFile`)
   - This convertToFile node performs automated tasks as part of the workflow.
   - 操作: toBinary
11. **Final Data** (`set`)
   - This set node performs automated tasks as part of the workflow.
12. **CREATE** (`httpRequest`)
   - Create Link
13. **UPDATE** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
14. **IF Slug available** (`if`)
   - This if node performs automated tasks as part of the workflow.
15. **Final Meta** (`aggregate`)
   - This aggregate node performs automated tasks as part of the workflow.
16. **Host Screenshot** (`github`)
   - This github node performs automated tasks as part of the workflow.
   - 资源: file
17. **Host OGImage** (`github`)
   - This github node performs automated tasks as part of the workflow.
   - 资源: file
18. **Host Favicon** (`github`)
   - This github node performs automated tasks as part of the workflow.
   - 资源: file
19. **Edit Fields** (`set`)
   - This set node performs automated tasks as part of the workflow.
20. **Download final OG** (`httpRequest`)
   - Download Final OGI
21. **Download Favicon** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
22. **Method 2 - META** (`set`)
   - This set node performs automated tasks as part of the workflow.
23. **Method 3 - META1** (`set`)
   - This set node performs automated tasks as part of the workflow.
24. **Method 1 - SCR** (`httpRequest`)
25. **Method 2 - SCR** (`httpRequest`)
26. **Final SCR** (`aggregate`)
   - This aggregate node performs automated tasks as part of the workflow.
27. **Shortened URL** (`set`)
   - This set node performs automated tasks as part of the workflow.
28. **n8n Form Trigger** (`formTrigger`)
   - This formTrigger node performs automated tasks as part of the workflow.
29. **Respond to Webhook** (`respondToWebhook`)
   - This respondToWebhook node performs automated tasks as part of the workflow.
30. **Scan URL (Community)** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
31. **If Node** (`if`)
   - This if node performs automated tasks as part of the workflow.
32. **If1** (`if`)
   - This if node performs automated tasks as part of the workflow.
33. **Check Reviews (Community)** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
34. **Norton** (`set`)
   - This set node performs automated tasks as part of the workflow.
35. **bitdefender** (`set`)
   - This set node performs automated tasks as part of the workflow.
36. **HTML** (`html`)
   - This html node performs automated tasks as part of the workflow.
   - 操作: extractHtmlContent
37. **(Fraud Check)** (`httpRequest`)
   - Bitdefender
38. **(Others)** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
39. **If2** (`if`)
   - This if node performs automated tasks as part of the workflow.
40. **set unsafe** (`set`)
   - This set node performs automated tasks as part of the workflow.
41. **If3** (`if`)
   - This if node performs automated tasks as part of the workflow.
42. **PhishTank** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
43. **IF GH invaild** (`if`)
   - This if node performs automated tasks as part of the workflow.
44. **Method 4 - META** (`set`)
   - This set node performs automated tasks as part of the workflow.
45. **IF dub invaild** (`if`)
   - This if node performs automated tasks as part of the workflow.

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

- **创建时间**: 2025-09-29T07:07:55.314615
- **更新时间**: 2025-09-29T07:07:55.314661
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
