# Selenium Ultimate Scraper Workflow

## 工作流概述

Automated workflow: Selenium Ultimate Scraper Workflow. This workflow integrates 14 different services: convertToFile, stickyNote, httpRequest, webhook, code. It contains 137 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `1711_Limit_Code_Automate_Webhook.json`
- **工作流名称**: Selenium Ultimate Scraper Workflow
- **触发方式**: Webhook触发, Webhook触发, Webhook触发, Webhook触发, Webhook触发, Webhook触发, Webhook触发, Webhook触发, Webhook触发, Webhook触发
- **节点数量**: 51 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **No Op**

## 工作流结构

- **功能节点**: 51 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 305 个连接

### 节点列表

#### 主要功能节点

1. **Extract First Url Match** (`html`)
   - This html node performs automated tasks as part of the workflow.
   - 操作: extractHtmlContent
2. **OpenAI Chat Model** (`noOp`)
   - This lmChatOpenAi node performs automated tasks as part of the workflow.
3. **Clean Webdriver ** (`httpRequest`)
   - Script to delete traces of selenium in the browser 
4. **Delete Session** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
5. **Delete Session2** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
6. **If Block1** (`if`)
   - This if node performs automated tasks as part of the workflow.
7. **Delete Session3** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
8. **Limit** (`limit`)
   - This limit node performs automated tasks as part of the workflow.
9. **Delete Session1** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
10. **Delete Session4** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
11. **Success with cookie** (`respondToWebhook`)
   - This respondToWebhook node performs automated tasks as part of the workflow.
12. **Respond to Webhook2** (`respondToWebhook`)
   - This respondToWebhook node performs automated tasks as part of the workflow.
13. **Code** (`code`)
   - This code node performs automated tasks as part of the workflow.
14. **Delete Session5** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
15. **If Node** (`if`)
   - This if node performs automated tasks as part of the workflow.
16. **Inject Cookie** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
17. **Respond to Webhook3** (`respondToWebhook`)
   - This respondToWebhook node performs automated tasks as part of the workflow.
18. **Success** (`respondToWebhook`)
   - This respondToWebhook node performs automated tasks as part of the workflow.
19. **Go on url** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
20. **Delete Session6** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
21. **Information Extractor** (`noOp`)
   - This informationExtractor node performs automated tasks as part of the workflow.
22. **Check if empty of NA** (`if`)
   - This if node performs automated tasks as part of the workflow.
23. **If Block** (`if`)
   - This if node performs automated tasks as part of the workflow.
24. **Google search Query ** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
25. **Create Selenium Session** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
26. **Get ScreenShot 1** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
27. **Refresh browser** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
28. **Get ScreenShot ** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
29. **Convert to File** (`convertToFile`)
   - This convertToFile node performs automated tasks as part of the workflow.
   - 操作: toBinary
30. **Convert to File1** (`convertToFile`)
   - This convertToFile node performs automated tasks as part of the workflow.
   - 操作: toBinary
31. **Delete Session7** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
32. **Edit Fields (For testing prupose )** (`set`)
   - This set node performs automated tasks as part of the workflow.
33. **Get ScreenShot 2** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
34. **Convert to File2** (`convertToFile`)
   - This convertToFile node performs automated tasks as part of the workflow.
   - 操作: toBinary
35. **Go on ip-api.com** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
36. **Delete Session8** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
37. **Resize browser window** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
38. **OpenAI** (`noOp`)
   - This openAi node performs automated tasks as part of the workflow.
   - 操作: analyze
   - 资源: image
39. **OpenAI1** (`noOp`)
   - This openAi node performs automated tasks as part of the workflow.
   - 操作: analyze
   - 资源: image
40. **Information Extractor1** (`noOp`)
   - This informationExtractor node performs automated tasks as part of the workflow.
41. **OpenAI Chat Model1** (`noOp`)
   - This lmChatOpenAi node performs automated tasks as part of the workflow.
42. **Information Extractor2** (`noOp`)
   - This informationExtractor node performs automated tasks as part of the workflow.
43. **OpenAI Chat Model2** (`noOp`)
   - This lmChatOpenAi node performs automated tasks as part of the workflow.
44. **Webhook** (`webhook`)
   - This webhook node performs automated tasks as part of the workflow.
45. **If Target Url** (`if`)
   - This if node performs automated tasks as part of the workflow.
46. **If1** (`if`)
   - This if node performs automated tasks as part of the workflow.
47. **Go on url1** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
48. **If2** (`if`)
   - This if node performs automated tasks as part of the workflow.
49. **Go on url2** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
50. **If3** (`if`)
   - This if node performs automated tasks as part of the workflow.
51. **Go on url3** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.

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

- **创建时间**: 2025-09-29T07:07:47.843823
- **更新时间**: 2025-09-29T07:07:47.843838
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
