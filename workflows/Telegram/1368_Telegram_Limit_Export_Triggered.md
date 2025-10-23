# 🦜✨Use OpenAI to Transcribe Audio + Summarize with AI + Save to Google Drive

## 工作流概述

Automated workflow: 🦜✨Use OpenAI to Transcribe Audio + Summarize with AI + Save to Google Drive. This workflow integrates 12 different services: filter, stickyNote, googleDriveTrigger, telegram, googleDrive. It contains 47 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `1368_Telegram_Limit_Export_Triggered.json`
- **工作流名称**: 🦜✨Use OpenAI to Transcribe Audio + Summarize with AI + Save to Google Drive
- **触发方式**: 手动触发, 自动触发
- **节点数量**: 25 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **Gmail**
- **Google Drive**
- **Google Drive Trigger**
- **No Op**
- **Telegram**

## 工作流结构

- **功能节点**: 25 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 14 个连接

### 节点列表

#### 主要功能节点

1. **Gmail User for Approval** (`gmail`)
   - This gmail node performs automated tasks as part of the workflow.
   - 操作: sendAndWait
2. **Set Config** (`set`)
   - This set node performs automated tasks as part of the workflow.
3. **Transcribe with OpenAI** (`noOp`)
   - This openAi node performs automated tasks as part of the workflow.
   - 操作: transcribe
   - 资源: audio
4. **Filter by .m4a extension** (`filter`)
   - This filter node performs automated tasks as part of the workflow.
5. **Limit to last file** (`limit`)
   - This limit node performs automated tasks as part of the workflow.
6. **Download audio file** (`googleDrive`)
   - This googleDrive node performs automated tasks as part of the workflow.
   - 操作: download
7. **Search Google Drive** (`googleDrive`)
   - This googleDrive node performs automated tasks as part of the workflow.
   - 资源: fileFolder
8. **Send Telegram Message** (`telegram`)
   - This telegram node performs automated tasks as part of the workflow.
9. **Send Gmail Message** (`gmail`)
   - This gmail node performs automated tasks as part of the workflow.
10. **Email Content Formatter** (`noOp`)
   - This openAi node performs automated tasks as part of the workflow.
11. **Summarize to Structured JSON** (`noOp`)
   - This openAi node performs automated tasks as part of the workflow.
12. **Summarize to JSON** (`noOp`)
   - This openAi node performs automated tasks as part of the workflow.
13. **Convert JSON to Markdown** (`noOp`)
   - This openAi node performs automated tasks as part of the workflow.
14. **Get Filename for JSON** (`set`)
   - This set node performs automated tasks as part of the workflow.
15. **Get Filename for Markdown** (`set`)
   - This set node performs automated tasks as part of the workflow.
16. **Save JSON file to Google Drive** (`googleDrive`)
   - This googleDrive node performs automated tasks as part of the workflow.
   - 操作: createFromText
17. **Save Markdown file to Google Drive** (`googleDrive`)
   - This googleDrive node performs automated tasks as part of the workflow.
   - 操作: createFromText
18. **Get JSON File Meta** (`googleDrive`)
   - This googleDrive node performs automated tasks as part of the workflow.
   - 资源: fileFolder
19. **Get Markdown File Meta** (`googleDrive`)
   - This googleDrive node performs automated tasks as part of the workflow.
   - 资源: fileFolder
20. **Prepare Response JSON** (`set`)
   - This set node performs automated tasks as part of the workflow.
21. **Prepare Response Markdown** (`set`)
   - This set node performs automated tasks as part of the workflow.
22. **Merge All Paths** (`merge`)
   - This merge node performs automated tasks as part of the workflow.
23. **Save Raw Transcript to Google Drive** (`googleDrive`)
   - This googleDrive node performs automated tasks as part of the workflow.
   - 操作: createFromText
24. **Start Workflow** (`manualTrigger`)
   - This manualTrigger node performs automated tasks as part of the workflow.
25. **On File Created Trigger** (`googleDriveTrigger`)
   - This googleDriveTrigger node performs automated tasks as part of the workflow.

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

- **创建时间**: 2025-09-29T07:07:56.992047
- **更新时间**: 2025-09-29T07:07:56.992083
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
