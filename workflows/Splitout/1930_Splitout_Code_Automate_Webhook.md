# AI powered SEO Keyword Research Automation - The vibe Marketer

## 工作流概述

Automated workflow: AI powered SEO Keyword Research Automation - The vibe Marketer. This workflow integrates 14 different services: webhook, stickyNote, code, agent, splitOut. It contains 41 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `1930_Splitout_Code_Automate_Webhook.json`
- **工作流名称**: AI powered SEO Keyword Research Automation - The vibe Marketer
- **触发方式**: Webhook触发
- **节点数量**: 26 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **N8N Nodes Dataforseo.Data For Seo**
- **No Op**
- **Noco Db**
- **Slack**

## 工作流结构

- **功能节点**: 26 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 14 个连接

### 节点列表

#### 主要功能节点

1. **OpenAI Chat Model** (`noOp`)
   - This lmChatOpenAi node performs automated tasks as part of the workflow.
2. **Structured Output Parser** (`noOp`)
   - This outputParserStructured node performs automated tasks as part of the workflow.
3. **Topic Expansion** (`noOp`)
   - This agent node performs automated tasks as part of the workflow.
4. **Competitor Analysis** (`noOp`)
   - This agent node performs automated tasks as part of the workflow.
5. **Keyword Difficulty** (`n8n-nodes-dataforseo.dataForSeo`)
   - This dataForSeo node performs automated tasks as part of the workflow.
   - 操作: get-keyword-difficulty
   - 资源: labs
6. **Search Volume & CPC** (`n8n-nodes-dataforseo.dataForSeo`)
   - This dataForSeo node performs automated tasks as part of the workflow.
   - 资源: keywords_data
7. **split primary keywords** (`splitOut`)
   - This splitOut node performs automated tasks as part of the workflow.
8. **OpenAI Chat Model2** (`noOp`)
   - This lmChatOpenAi node performs automated tasks as part of the workflow.
9. **Keyword Ranking per URL** (`n8n-nodes-dataforseo.dataForSeo`)
   - This dataForSeo node performs automated tasks as part of the workflow.
   - 操作: get-ranked-keywords
   - 资源: labs
10. **Final Keyword Strategy** (`noOp`)
   - This agent node performs automated tasks as part of the workflow.
11. **Get Input from NocoDB** (`webhook`)
   - This webhook node performs automated tasks as part of the workflow.
12. **Split the Competitor URLs** (`splitOut`)
   - This splitOut node performs automated tasks as part of the workflow.
13. **Set relevant fields** (`set`)
   - This set node performs automated tasks as part of the workflow.
14. **OpenAI Chat Model1** (`noOp`)
   - This lmChatOpenAi node performs automated tasks as part of the workflow.
15. **Format Json and add Competitor URLs** (`code`)
   - This code node performs automated tasks as part of the workflow.
16. **Aggregate SV & CPC** (`aggregate`)
   - This aggregate node performs automated tasks as part of the workflow.
17. **Aggregate KWD** (`aggregate`)
   - This aggregate node performs automated tasks as part of the workflow.
18. **Merge SV, CPC & KWD** (`merge`)
   - This merge node performs automated tasks as part of the workflow.
19. **Merge Topic Expansion, SV, CPC & KWD** (`merge`)
   - This merge node performs automated tasks as part of the workflow.
20. **Aggregate Competitor Analysis** (`aggregate`)
   - This aggregate node performs automated tasks as part of the workflow.
21. **Merge Everything** (`merge`)
   - This merge node performs automated tasks as part of the workflow.
22. **Write Content Brief ** (`nocoDb`)
   - This nocoDb node performs automated tasks as part of the workflow.
   - 操作: create
23. **Update Status - Done** (`nocoDb`)
   - This nocoDb node performs automated tasks as part of the workflow.
   - 操作: update
24. **Send Notification** (`slack`)
   - This slack node performs automated tasks as part of the workflow.
25. **Start Notification** (`slack`)
   - This slack node performs automated tasks as part of the workflow.
26. **Update Status - Started** (`nocoDb`)
   - This nocoDb node performs automated tasks as part of the workflow.
   - 操作: update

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

- **创建时间**: 2025-09-29T07:07:54.617344
- **更新时间**: 2025-09-29T07:07:54.617503
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
