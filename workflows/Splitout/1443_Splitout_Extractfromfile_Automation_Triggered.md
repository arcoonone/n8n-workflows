# Extract spend details (template)

## 工作流概述

Automated workflow: Extract spend details (template). This workflow integrates 14 different services: stickyNote, gmailTrigger, lmChatGoogleGemini, splitOut, chainLlm. It contains 29 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `1443_Splitout_Extractfromfile_Automation_Triggered.json`
- **工作流名称**: Extract spend details (template)
- **触发方式**: 自动触发, 自动触发
- **节点数量**: 21 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **Gmail Trigger**
- **Google Sheets**
- **No Op**

## 工作流结构

- **功能节点**: 21 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 5 个连接

### 节点列表

#### 主要功能节点

1. **Get invoice** (`gmailTrigger`)
   - This gmailTrigger node performs automated tasks as part of the workflow.
2. **Get payment** (`gmailTrigger`)
   - This gmailTrigger node performs automated tasks as part of the workflow.
3. **Extract invoice** (`extractFromFile`)
   - No attachements
   - 操作: pdf
4. **Extract payment** (`extractFromFile`)
   - No attachements
   - 操作: pdf
5. **HTML** (`html`)
   - ".spend-table" here is an example when the email use "spend" html tags to display each spends.
e.g.
<div class=spend-table>Spend 1</div>
<div class=spend-table>Spend 2</div>
   - 操作: extractHtmlContent
6. **Split Out** (`splitOut`)
   - This splitOut node performs automated tasks as part of the workflow.
7. **Structured Output Parser1** (`noOp`)
   - This outputParserStructured node performs automated tasks as part of the workflow.
8. **Google Gemini Chat Model1** (`noOp`)
   - This lmChatGoogleGemini node performs automated tasks as part of the workflow.
9. **Send** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
   - 操作: append
10. **Set data 0** (`set`)
   - This set node performs automated tasks as part of the workflow.
11. **Set data 1** (`set`)
   - This set node performs automated tasks as part of the workflow.
12. **Set data 2** (`set`)
   - This set node performs automated tasks as part of the workflow.
13. **Invoice data** (`set`)
   - This set node performs automated tasks as part of the workflow.
14. **Payment data** (`set`)
   - This set node performs automated tasks as part of the workflow.
15. **Switch** (`switch`)
   - This switch node performs automated tasks as part of the workflow.
16. **Groq Chat Model** (`noOp`)
   - This lmChatGroq node performs automated tasks as part of the workflow.
17. **Structured Output Parser** (`noOp`)
   - This outputParserStructured node performs automated tasks as part of the workflow.
18. **Send1** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
   - 操作: append
19. **Extract details1** (`noOp`)
   - This chainLlm node performs automated tasks as part of the workflow.
20. **Merge** (`merge`)
   - This merge node performs automated tasks as part of the workflow.
21. **Extract details** (`noOp`)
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

- **创建时间**: 2025-09-29T07:07:53.994445
- **更新时间**: 2025-09-29T07:07:53.994455
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
