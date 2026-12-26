import { describe, expect, it } from "vitest";
import type {
  ByokCredentialStatus,
} from "../contracts";
import {
  configuredByokModelOptions,
} from "../modelSelection";

const byokStatuses: ByokCredentialStatus[] = [
  {
    provider_id: "openrouter",
    display_name: "OpenRouter DeepSeek",
    base_url: "https://openrouter.ai/api/v1",
    model_id: "deepseek/deepseek-v4-flash-0731",
    protocol: "openai_chat_completions",
    configured: true,
    masked_key: "sk-or-****1234",
    expires_at: "2026-08-20T08:00:00Z",
    writable: true,
    source: "user_key",
    updated_at: "2026-08-17T08:00:00Z",
  },
  {
    provider_id: "siliconflow",
    display_name: "硅基流动",
    base_url: "https://api.siliconflow.cn/v1",
    model_id: "Pro/zai-org/GLM-4.7",
    protocol: "openai_chat_completions",
    configured: true,
    masked_key: "sk-****5678",
    expires_at: "2026-08-20T08:00:00Z",
    writable: true,
    source: "user_key",
    updated_at: "2026-08-17T08:00:00Z",
  },
];

describe("configuredByokModelOptions", () => {
  it("把账号已保存的自定义连接映射成 user_key 模型", () => {
    expect(configuredByokModelOptions(byokStatuses)).toEqual([
      expect.objectContaining({
        provider_id: "openrouter",
        model_id: "deepseek/deepseek-v4-flash-0731",
        model_source: "user_key",
        company: "OpenRouter DeepSeek",
        display_name: "deepseek/deepseek-v4-flash-0731",
        user_selectable: true,
      }),
      expect.objectContaining({
        provider_id: "siliconflow",
        model_id: "Pro/zai-org/GLM-4.7",
        company: "硅基流动",
      }),
    ]);
  });

  it("没有保存连接时不生成 BYOK 模型", () => {
    expect(configuredByokModelOptions([])).toEqual([]);
  });

  it("接受连接自身保存的自定义模型 ID", () => {
    const [model] = configuredByokModelOptions([
      { ...byokStatuses[0]!, model_id: "vendor/custom-model" },
    ]);
    expect(model?.model_id).toBe("vendor/custom-model");
    expect(model?.provider_id).toBe("openrouter");
  });

  it("把一个连接下的多个模型全部暴露给选择器", () => {
    const options = configuredByokModelOptions([
      {
        ...byokStatuses[0]!,
        models: [
          { model_id: "model-a", display_name: "Model A", context_length: 8192, max_tokens: 1024 },
          { model_id: "model-b", display_name: "Model B", context_length: 32768, max_tokens: 4096 },
        ],
      },
    ]);
    expect(options.map((model) => [model.model_id, model.display_name, model.context_length])).toEqual([
      ["model-a", "Model A", 8192],
      ["model-b", "Model B", 32768],
    ]);
  });
});
