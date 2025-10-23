# Spot Workplace Discrimination Patterns with AI

## 工作流概述

Automated workflow: Spot Workplace Discrimination Patterns with AI. This workflow integrates 12 different services: stickyNote, httpRequest, code, chainLlm, merge. It contains 49 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `1666_Code_Manual_Automation_Webhook.json`
- **工作流名称**: Spot Workplace Discrimination Patterns with AI
- **触发方式**: 手动触发
- **节点数量**: 26 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **Http Request**
- **No Op**

## 工作流结构

- **功能节点**: 26 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 39 个连接

### 节点列表

#### 主要功能节点

1. **When clicking ‘Test workflow’** (`manualTrigger`)
   - This manualTrigger node performs automated tasks as part of the workflow.
2. **OpenAI Chat Model1** (`noOp`)
   - This lmChatOpenAi node performs automated tasks as part of the workflow.
3. **OpenAI Chat Model2** (`noOp`)
   - This lmChatOpenAi node performs automated tasks as part of the workflow.
4. **Merge** (`merge`)
   - This merge node performs automated tasks as part of the workflow.
5. **OpenAI Chat Model** (`noOp`)
   - This lmChatOpenAi node performs automated tasks as part of the workflow.
6. **SET company_name** (`set`)
   - This set node performs automated tasks as part of the workflow.
7. **Define dictionary of demographic keys** (`set`)
   - This set node performs automated tasks as part of the workflow.
8. **ScrapingBee Search Glassdoor** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
9. **Extract company url path** (`html`)
   - This html node performs automated tasks as part of the workflow.
   - 操作: extractHtmlContent
10. **ScrapingBee GET company page contents** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
11. **Extract reviews page url path** (`html`)
   - This html node performs automated tasks as part of the workflow.
   - 操作: extractHtmlContent
12. **ScrapingBee GET Glassdoor Reviews Content** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
13. **Extract Overall Review Summary** (`html`)
   - This html node performs automated tasks as part of the workflow.
   - 操作: extractHtmlContent
14. **Extract Demographics Module** (`html`)
   - This html node performs automated tasks as part of the workflow.
   - 操作: extractHtmlContent
15. **Extract overall ratings and distribution percentages** (`noOp`)
   - This informationExtractor node performs automated tasks as part of the workflow.
16. **Extract demographic distributions** (`noOp`)
   - This informationExtractor node performs automated tasks as part of the workflow.
17. **Define contributions to variance** (`set`)
   - This set node performs automated tasks as part of the workflow.
18. **Set variance and std_dev** (`set`)
   - This set node performs automated tasks as part of the workflow.
19. **Calculate P-Scores** (`code`)
   - This code node performs automated tasks as part of the workflow.
20. **Sort Effect Sizes** (`set`)
   - This set node performs automated tasks as part of the workflow.
21. **Calculate Z-Scores and Effect Sizes** (`set`)
   - This set node performs automated tasks as part of the workflow.
22. **Format dataset for scatterplot** (`code`)
   - This code node performs automated tasks as part of the workflow.
23. **Specify additional parameters for scatterplot** (`set`)
   - This set node performs automated tasks as part of the workflow.
24. **Quickchart Scatterplot** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
25. **QuickChart Bar Chart** (`quickChart`)
   - This quickChart node performs automated tasks as part of the workflow.
26. **Text Analysis of Bias Data** (`noOp`)
   - This chainLlm node performs automated tasks as part of the workflow.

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

- **创建时间**: 2025-09-29T07:07:43.524000
- **更新时间**: 2025-09-29T07:07:43.524081
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
