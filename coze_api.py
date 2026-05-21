import os
import json
import requests

try:
    from dotenv import load_dotenv
    load_dotenv()
except Exception:
    pass


def call_coze_ai(prompt):
    """
    调用 Coze 工作流 API 获取 AI 响应。
    
    Args:
        prompt (str): 发送给 Coze 工作流的提示词
    
    Returns:
        str: Coze 工作流的响应内容
    """
    # 从环境变量获取配置
    COZE_RUN_URL = os.getenv("COZE_RUN_URL")
    COZE_PROJECT_TOKEN = os.getenv("COZE_PROJECT_TOKEN")
    
    if not COZE_RUN_URL:
        return "⚠️ 缺少环境变量 COZE_RUN_URL，请检查 .env 文件。"
    
    if not COZE_PROJECT_TOKEN:
        return "⚠️ 缺少环境变量 COZE_PROJECT_TOKEN，请检查 .env 文件。"
    
    # 使用工作流调用格式
    headers = {
        "Authorization": f"Bearer {COZE_PROJECT_TOKEN}",
        "Content-Type": "application/json",
    }
    
    # 使用payload
    payload_raw = json.dumps({
        "prompt": prompt
    })
    
    payload = json.loads(payload_raw)
    
    try:
        print("=" * 80)
        print("正在调用 Coze 工作流 API")
        print(f"URL: {COZE_RUN_URL}")
        print("Prompt 前 500 字：")
        print(prompt[:500])
        print("=" * 80)
        
        # 非流式请求
        response = requests.post(
            COZE_RUN_URL,
            headers=headers,
            json=payload,
            timeout=120
        )
        
        print(f"Coze HTTP 状态码：{response.status_code}")
        
        if response.status_code != 200:
            return (
                f"⚠️ Coze 工作流 API 调用失败，状态码：{response.status_code}\n\n"
                f"错误信息：\n{response.text}"
            )
        
        # 解析非流式响应
        try:
            response_data = response.json()
            
            # 提取文本
            result = ""
            if isinstance(response_data, dict):
                # llm_response
                llm_response = response_data.get("llm_response")
                if llm_response and isinstance(llm_response, str):
                    result = llm_response
                else:
                    # 其他常见的响应字段
                    for key in ["content", "text", "answer", "output", "message", "data"]:
                        value = response_data.get(key)
                        if value:
                            if isinstance(value, str):
                                result = value
                                break
                            elif isinstance(value, dict):
                                # 如果是字典，尝试从里面找文本字段
                                for inner_key in ["content", "text", "answer", "output"]:
                                    inner_value = value.get(inner_key)
                                    if isinstance(inner_value, str) and inner_value.strip():
                                        result = inner_value
                                        break
                                if result:
                                    break
                
                
                if not result:
                    result = json.dumps(response_data, ensure_ascii=False, indent=2)
            else:
                
                result = response.text
        
        except Exception:
            
            result = response.text
        
        if not result.strip():
            return "⚠️ Coze 工作流 API 返回了空响应，请检查工作流配置。"
        
        return result
        
    except requests.exceptions.Timeout:
        return "⚠️ Coze 工作流 API 请求超时，请稍后重试。"
    except Exception as e:
        return f"⚠️ 调用 Coze 工作流 API 时发生错误：{str(e)}"
