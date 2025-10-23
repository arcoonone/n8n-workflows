# puq-docker-immich-deploy

## 工作流概述

Automated workflow: puq-docker-immich-deploy. This workflow integrates 9 different services: webhook, stickyNote, code, switch, set. It contains 41 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `1966_Code_Webhook_Automation_Webhook.json`
- **工作流名称**: puq-docker-immich-deploy
- **触发方式**: Webhook触发, Webhook触发, Webhook触发
- **节点数量**: 34 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **Ssh**
- **Webhook**

## 工作流结构

- **功能节点**: 34 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 27 个连接

### 节点列表

#### 主要功能节点

1. **If Node** (`if`)
   - This if node performs automated tasks as part of the workflow.
2. **Parametrs** (`set`)
   - This set node performs automated tasks as part of the workflow.
3. **API** (`webhook`)
   - This webhook node performs automated tasks as part of the workflow.
4. **422-Invalid server domain** (`respondToWebhook`)
   - This respondToWebhook node performs automated tasks as part of the workflow.
5. **Code1** (`code`)
   - This code node performs automated tasks as part of the workflow.
6. **SSH** (`ssh`)
   - This ssh node performs automated tasks as part of the workflow.
7. **Container Actions** (`switch`)
   - This switch node performs automated tasks as part of the workflow.
8. **Service Actions** (`switch`)
   - This switch node performs automated tasks as part of the workflow.
9. **API answer** (`respondToWebhook`)
   - This respondToWebhook node performs automated tasks as part of the workflow.
10. **Inspect** (`set`)
   - This set node performs automated tasks as part of the workflow.
11. **Stat** (`set`)
   - This set node performs automated tasks as part of the workflow.
12. **Start** (`set`)
   - This set node performs automated tasks as part of the workflow.
13. **Stop** (`set`)
   - This set node performs automated tasks as part of the workflow.
14. **Test Connection1** (`set`)
   - This set node performs automated tasks as part of the workflow.
15. **Deploy** (`set`)
   - This set node performs automated tasks as part of the workflow.
16. **Suspend** (`set`)
   - This set node performs automated tasks as part of the workflow.
17. **Terminated** (`set`)
   - This set node performs automated tasks as part of the workflow.
18. **Unsuspend** (`set`)
   - This set node performs automated tasks as part of the workflow.
19. **Mount Disk** (`set`)
   - This set node performs automated tasks as part of the workflow.
20. **Unmount Disk** (`set`)
   - This set node performs automated tasks as part of the workflow.
21. **Log** (`set`)
   - This set node performs automated tasks as part of the workflow.
22. **ChangePackage** (`set`)
   - This set node performs automated tasks as part of the workflow.
23. **Deploy-docker-compose** (`set`)
   - This set node performs automated tasks as part of the workflow.
24. **Version** (`set`)
   - This set node performs automated tasks as part of the workflow.
25. **Users** (`set`)
   - This set node performs automated tasks as part of the workflow.
26. **If1** (`if`)
   - This if node performs automated tasks as part of the workflow.
27. **nginx** (`set`)
   - This set node performs automated tasks as part of the workflow.
28. **Container Stat** (`switch`)
   - This switch node performs automated tasks as part of the workflow.
29. **GET ACL** (`set`)
   - This set node performs automated tasks as part of the workflow.
30. **SET ACL** (`set`)
   - This set node performs automated tasks as part of the workflow.
31. **GET NET** (`set`)
   - This set node performs automated tasks as part of the workflow.
32. **Dependent containers Stat** (`set`)
   - This set node performs automated tasks as part of the workflow.
33. **Change Password** (`set`)
   - This set node performs automated tasks as part of the workflow.
34. **Immich** (`switch`)
   - This switch node performs automated tasks as part of the workflow.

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

- **创建时间**: 2025-09-29T07:07:43.875087
- **更新时间**: 2025-09-29T07:07:43.875105
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
