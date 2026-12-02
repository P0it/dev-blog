import type { NextConfig } from "next";

// Storage 이미지를 /_next/image 로 최적화하려면 원본 호스트를 허용해야 한다.
const supabaseHost = new URL(
  process.env.NEXT_PUBLIC_SUPABASE_URL ?? "https://wzaqtubtqwpddouevwbk.supabase.co",
).hostname;

// 「AI Agent 개발 입문」(ai-agent 26편)을 2026-12-02 비공개로 돌렸다 — 같은 주제를 /basics 형식으로 다시 쓴
// 「AI Agent, 기초부터 하나씩」(agent-basics)·「Agent SDK로 직접 만들어 보기」로 옮긴다. 옛 주소 → 그 주제를 이어받은 새 글.
const RETIRED_POSTS: [string, string][] = [
  ["ai-agent-vs-chatbot", "llm-tool-agent-first-step"],
  ["llm-tool-calling-json-schema", "llm-tool-agent-first-step"],
  ["ai-agent-loop-stop-conditions", "agent-loop-stop-reason-cost-caching"],
  ["langchain-init-chat-model-switch-provider", "langchain-create-agent-vs-hand-loop"],
  ["llm-structured-output-pydantic-langchain", "llm-structured-output-schema-validation"],
  ["ai-agent-tool-design-description-schema", "tool-description-json-schema-design"],
  ["langchain-create-agent-loop-anatomy", "langchain-create-agent-vs-hand-loop"],
  ["langchain-middleware-hooks-guardrails", "langchain-middleware-hooks-pii-limit"],
  ["langchain-agent-memory-context-engineering", "agent-context-window-memory-summarize"],
  ["agentic-rag-search-as-tool-langchain", "agentic-rag-search-tool-basics"],
  ["langgraph-state-node-edge-intro", "langgraph-state-node-edge-basics"],
  ["langgraph-rebuild-agent-graph-by-hand", "langgraph-rebuild-create-agent-toolnode-command"],
  ["workflow-vs-agent-chaining-routing", "agent-or-workflow-llm-judgment"],
  ["workflow-parallel-orchestrator-evaluator", "langgraph-parallel-send-evaluator-loop"],
  ["langgraph-interrupt-human-approval-checkpoint", "agent-human-approval-interrupt"],
  ["langgraph-state-design-retry-error-path", "langgraph-retry-error-handler-time-travel"],
  ["multi-agent-when-to-split", "multi-agent-orchestrator-when-to-split"],
  ["subagent-vs-handoff-langchain", "support-router-handoff-memory-guardrails"],
  ["deep-agents-plan-files-skills", "deep-agents-todos-files-subagents-skills"],
  ["mcp-host-client-server-primitives", "mcp-host-client-server-basics"],
  ["python-mcp-server-ticket-desk", "mcp-server-python-sdk-auth-basics"],
  ["mcp-client-agent-adapters-security", "mcp-client-external-server-handover-adr"],
  ["agent-evaluation-tracing-trajectory", "agent-evaluation-trace-llm-judge"],
  ["agent-security-prompt-injection-trifecta", "agent-prompt-injection-lethal-trifecta"],
  ["helpdesk-agent-service-fastapi-sse", "agent-service-fastapi-sse-production"],
  ["agent-service-docker-eval-adr", "mcp-client-external-server-handover-adr"],
];

const nextConfig: NextConfig = {
  reactStrictMode: true,
  async redirects() {
    return [
      { source: "/series/ai-agent", destination: "/series/agent-basics", permanent: true },
      ...RETIRED_POSTS.map(([from, to]) => ({ source: `/posts/${from}`, destination: `/posts/${to}`, permanent: true })),
    ];
  },
  images: {
    remotePatterns: [
      { protocol: "https", hostname: supabaseHost, pathname: "/storage/v1/object/public/**" },
    ],
    // 변환 폭을 3단계로 묶어 변환 횟수(=Vercel 사용량)를 줄인다. src/lib/img.ts 의 WIDTHS 와 맞춘다.
    deviceSizes: [640, 1080, 1920],
    imageSizes: [384],
    qualities: [75],
    formats: ["image/webp"],
    // 업로드 파일명에 날짜·id·타임스탬프가 들어가 내용이 바뀌면 주소도 바뀐다 — 오래 캐시해도 안전.
    minimumCacheTTL: 31536000,
  },
  experimental: {
    // Server Action 본문 한도(기본 1MB) — 이미지 업로드용.
    // uploadImage 가 원본 8MB까지 받으므로(이후 sharp로 압축), 멀티파트
    // 오버헤드까지 감안해 여유 있게 12MB로. 8~12MB 구간은 액션이 친절히 막는다.
    serverActions: {
      bodySizeLimit: "12mb",
    },
  },
};

export default nextConfig;
