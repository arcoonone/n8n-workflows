# Colombian Invoices Processing

## 工作流概述

Automated workflow: Colombian Invoices Processing. This workflow integrates 19 different services: stickyNote, merge, switch, lmChatOpenAi, xml. It contains 29 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `1765_Code_Filter_Process_Triggered.json`
- **工作流名称**: Colombian Invoices Processing
- **触发方式**: 自动触发
- **节点数量**: 22 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **Gmail Trigger**
- **Google Drive**
- **Google Sheets**
- **No Op**

## 工作流结构

- **功能节点**: 22 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 6 个连接

### 节点列表

#### 主要功能节点

1. **Loop Over Items** (`splitInBatches`)
   - This splitInBatches node performs automated tasks as part of the workflow.
2. **OpenAI Chat Model** (`noOp`)
   - This lmChatOpenAi node performs automated tasks as part of the workflow.
3. **Calculator** (`noOp`)
   - This toolCalculator node performs automated tasks as part of the workflow.
4. **Structured Output Parser** (`noOp`)
   - This outputParserStructured node performs automated tasks as part of the workflow.
5. **On Email receipt** (`gmailTrigger`)
   - Executed every 30 minutes as it's for personal invoices, one can wait
6. **Get Filename and mimeType** (`code`)
   - This code node performs automated tasks as part of the workflow.
7. **Filter ZIP files only** (`filter`)
   - This filter node performs automated tasks as part of the workflow.
8. **Unzip Invoice** (`compression`)
   - This compression node performs automated tasks as part of the workflow.
9. **Just for style** (`noOp`)
   - This noOp node performs automated tasks as part of the workflow.
10. **Get filename and mimeType on extracted docs** (`code`)
   - This code node performs automated tasks as part of the workflow.
11. **Split XML and PDF** (`switch`)
   - This switch node performs automated tasks as part of the workflow.
12. **Extract PDF Data** (`extractFromFile`)
   - This extractFromFile node performs automated tasks as part of the workflow.
   - 操作: pdf
13. **Extract XML Data** (`extractFromFile`)
   - This extractFromFile node performs automated tasks as part of the workflow.
   - 操作: xml
14. **Convert to JSON** (`xml`)
   - This xml node performs automated tasks as part of the workflow.
15. **Append both Docs** (`merge`)
   - This merge node performs automated tasks as part of the workflow.
16. **Aggregate all Data into 1 list** (`aggregate`)
   - This aggregate node performs automated tasks as part of the workflow.
17. **Extract Data from PDF and XML** (`noOp`)
   - This agent node performs automated tasks as part of the workflow.
18. **Create initial PDF** (`googleDrive`)
   - This googleDrive node performs automated tasks as part of the workflow.
19. **Merge both flows** (`merge`)
   - This merge node performs automated tasks as part of the workflow.
20. **Update PDF with actual name** (`googleDrive`)
   - This googleDrive node performs automated tasks as part of the workflow.
   - 操作: update
21. **Get Current Date** (`code`)
   - Not in use actually...
22. **Create or update row** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
   - 操作: appendOrUpdate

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

- **创建时间**: 2025-09-29T07:07:43.626346
- **更新时间**: 2025-09-29T07:07:43.626359
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
