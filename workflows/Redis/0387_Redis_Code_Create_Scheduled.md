# Manualtrigger Workflow

## 工作流概述

Automated workflow: Manualtrigger Workflow. This workflow integrates 10 different services: stickyNote, httpRequest, code, scheduleTrigger, merge. It contains 29 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `0387_Redis_Code_Create_Scheduled.json`
- **工作流名称**: Manualtrigger Workflow
- **触发方式**: 手动触发, 定时触发
- **节点数量**: 16 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **Http Request**

## 工作流结构

- **功能节点**: 16 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 27 个连接

### 节点列表

#### 主要功能节点

1. **When clicking "Execute Workflow"** (`manualTrigger`)
   - This manualTrigger node performs automated tasks as part of the workflow.
2. **Get Meraki Organizations** (`httpRequest`)
   - This node uses an API call to Meraki using the URL {{ $env.API_BASE_URL }}

the Authorization header is what is used to authenticate. You also have to set it to accept json
3. **Get Network IDs** (`httpRequest`)
   - This node uses a URL with an expression in the middle to do an API call for each ORG ID that was pulled to pull all the network's for each org
4. **Get Org Name & ID** (`set`)
   - This takes the output data from the previous node and changes the variables to better suit what we'll be using. 
5. **Combine latency to its respective Network** (`merge`)
   - This node matches on the NetworkID field, so that the networks we pulled earlier and the Loss / Latency can be combined into one dataset
6. **Makes Latency and Loss Filterable** (`set`)
   - Like before, This takes the output data from the previous node and changes the variables to better suit what we'll be using. 
7. **Filters Problematic sites** (`code`)
   - This node uses JavaScript to look at the calculated averages and if they pass the threshold for 300ms Latency or 2% Loss it will pass that site info forward
8. **Average Latency & Loss over 5m** (`code`)
   - This node uses JavaScript to calculate the average over the last 5 entries of packet loss and latency
9. **Get Uplink Loss and Latency** (`httpRequest`)
   - This uses a URL with an expression in the middle so that for each org ID it will pull the Loss and Latency for their uplinks. 
10. **Schedule Trigger** (`scheduleTrigger`)
   - schedules the workflow to run every 5 minutes mon-fri 8am-5pm
11. **Sets Network Variables** (`set`)
   - Like before, This takes the output data from the previous node and changes the variables to better suit what we'll be using. 
12. **Merge** (`merge`)
   - This looks at the problematic sites as well as the info from the database. It will pass on all non-matching as if the site name matches with the database then that means we have an open alert for that site already.
13. **Check if Alert Exists** (`redis`)
   - This node Looks to see if the alert already exists in the Redis database. If it does exist it won't alert us in Teams
   - 操作: get
14. **Create Response** (`code`)
   - If the alert isn't in the database all the Redis will respond with is "null" 

other n8n nodes see null as (no data) and show blank which is fair. So I made this node to look at the null responses and make a response of "false" for a "alertExists" variable. that way we have something to filter on
15. **Message Techs** (`microsoftTeams`)
   - sends an alert to Dispatch with info related to the site.
   - 资源: chatMessage
16. **Log the Alert** (`redis`)
   - Logs the alert and sets the TTL to 3h, after 3h Redis will delete the entry and if the site is still having issues, the next run of the workflow will notify us again
   - 操作: set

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

- **创建时间**: 2025-09-29T07:07:51.570255
- **更新时间**: 2025-09-29T07:07:51.570270
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
