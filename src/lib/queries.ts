import "server-only";
import { cache } from "react";
import { supabaseServer } from "@/lib/supabase/server";
import type {
  Post,
  Project,
  CategoryGroup,
  ThumbKind,
  ChipVariant,
  Locale,
  SeriesContext,
  GraphNode,
  PostGraph,
} from "@/lib/types";
import { SITE } from "@/lib/site";

// "2026-05-04T00:00:00Z" → "2026.05.04"
function fmtDate(iso: string | null): string {
  if (!iso) return "";
  const d = new Date(iso);
  const y = d.getFullYear();
  const m = String(d.getMonth() + 1).padStart(2, "0");
  const day = String(d.getDate()).padStart(2, "0");
  return `${y}.${m}.${day}`;
}

type CategoryRow = {
  slug: string;
  label: string;
  parent_slug: string | null;
  sort_order: number;
};

// 카드·목록용 컬럼 — body_md 를 뺀다. 글 한 편이 평균 37KB 라 목록·관련 글·시리즈를 select("*") 로 읽으면
// 빌드 한 번에 수백 MB 가 Supabase egress 로 나간다(2026-10 무료 한도 초과의 원인). 본문이 필요한 곳
// (상세·에디터·검색 스니펫)만 select("*") 를 쓴다. 새 컬럼을 posts 에 더하면 여기에도 넣어야 카드에 보인다.
const POST_CARD_COLUMNS =
  "slug,title,excerpt,category_slug,tags,thumb_kind,cover_image,cover_brightness,reading_min,is_featured,featured_chips,status,published_at,source_date,series_slug,series_order";

type PostRow = {
  slug: string;
  title: string;
  excerpt: string | null;
  body_md?: string | null; // 목록·카드 질의(POST_CARD_COLUMNS)는 본문을 읽지 않는다
  category_slug: string | null;
  tags: string[];
  thumb_kind: string;
  cover_image: string | null;
  cover_brightness: number | null;
  reading_min: string | null;
  is_featured: boolean;
  featured_chips: { variant: ChipVariant; label: string }[];
  status: string;
  published_at: string | null;
  source_date: string | null;
  title_en?: string | null;
  excerpt_en?: string | null;
  body_md_en?: string | null;
  translated_at?: string | null;
  series_slug?: string | null;
  series_order?: number | null;
};

type ProjectRow = {
  slug: string;
  name: string;
  year: string;
  tagline: string | null;
  logo_emoji: string | null;
  logo_bg: string | null;
  logo_url: string | null;
  status: string | null;
  body_md: string | null;
  stack: string[];
  url: string | null;
  host: string | null;
  platform: string | null;
  hero_media: string | null;
  hero_poster: string | null;
  shots: string[] | null;
  sort_order: number;
  visibility: string | null;
};

const PROJECT_HOSTS = ["vercel", "cloudflare", "local", "none"] as const;
// 판을 못 읽으면 폰으로 본다 — 지금까지 서 있던 모습이 그거라, 값이 비어도 아무것도 안 바뀐다.
const PROJECT_PLATFORMS = ["mobile", "web"] as const;

function rowToProject(r: ProjectRow): Project {
  const host = PROJECT_HOSTS.find((h) => h === r.host) ?? "none";
  return {
    slug: r.slug,
    name: r.name,
    year: r.year,
    tagline: r.tagline ?? "",
    logoEmoji: r.logo_emoji || "🧪",
    logoBg: r.logo_bg || "#1B1C1E",
    logoUrl: r.logo_url || null,
    status: r.status ?? "",
    visibility: r.visibility === "published" ? "published" : "draft",
    body: r.body_md ?? "",
    stack: r.stack ?? [],
    url: r.url || null,
    host,
    platform: PROJECT_PLATFORMS.find((p) => p === r.platform) ?? "mobile",
    heroMedia: r.hero_media || null,
    heroPoster: r.hero_poster || null,
    shots: r.shots ?? [],
  };
}

async function categoryLabelMap(): Promise<Map<string, string>> {
  const sb = supabaseServer();
  const { data, error } = await sb.from("categories").select("slug,label");
  if (error) throw error;
  return new Map((data ?? []).map((c) => [c.slug, c.label]));
}

function rowToPost(row: PostRow, labels: Map<string, string>): Post {
  const date = fmtDate(row.published_at);
  return {
    slug: row.slug,
    title: row.title,
    excerpt: row.excerpt ?? "",
    category: row.category_slug ? labels.get(row.category_slug) ?? row.category_slug : "",
    categorySlug: row.category_slug,
    tags: row.tags ?? [],
    date,
    publishedAt: row.published_at,
    sourceDate: row.source_date ?? null,
    readingMin: row.reading_min ?? "",
    thumbKind: (row.thumb_kind as ThumbKind) ?? "a",
    coverImage: row.cover_image ?? null,
    coverBrightness: row.cover_brightness ?? null,
    isFeatured: row.is_featured,
    featuredChips: row.featured_chips,
    year: date.slice(0, 4),
    bodyMd: row.body_md,
    status: (row.status === "published" ? "published" : "draft"),
    titleEn: row.title_en ?? null,
    excerptEn: row.excerpt_en ?? null,
    bodyMdEn: row.body_md_en ?? null,
    translatedAt: row.translated_at ?? null,
    seriesSlug: row.series_slug ?? null,
    seriesOrder: row.series_order ?? null,
  };
}

// 로케일에 맞춰 표시 필드를 결정. EN이 없으면 KO로 폴백.
export function localize(post: Post, locale: Locale): Post {
  if (locale !== "en") return post;
  const hasEn = !!(post.titleEn && post.titleEn.trim());
  if (!hasEn) return post;
  return {
    ...post,
    title: post.titleEn!,
    excerpt: post.excerptEn ?? post.excerpt,
    bodyMd: post.bodyMdEn ?? post.bodyMd,
  };
}

export async function getFeaturedPosts(): Promise<Post[]> {
  const sb = supabaseServer();
  const labels = await categoryLabelMap();
  const { data, error } = await sb
    .from("posts")
    .select(POST_CARD_COLUMNS)
    .eq("status", "published")
    .eq("is_featured", true)
    .order("published_at", { ascending: false });
  if (error) throw error;
  return (data as PostRow[]).map((r) => rowToPost(r, labels));
}

// offset 을 받는 이유: 홈에서 스크롤로 이어 받는다(/api/posts/recent).
// hasMore 는 limit+1 을 긁어서 판단한다 — count 쿼리를 한 번 더 치지 않으려고.
export async function getRecentPosts(
  limit = 6,
  offset = 0,
): Promise<{ posts: Post[]; hasMore: boolean }> {
  const sb = supabaseServer();
  const labels = await categoryLabelMap();
  const { data, error } = await sb
    .from("posts")
    .select(POST_CARD_COLUMNS)
    .eq("status", "published")
    .eq("is_featured", false)
    .order("published_at", { ascending: false })
    .range(offset, offset + limit);
  if (error) throw error;
  const rows = data as PostRow[];
  return {
    posts: rows.slice(0, limit).map((r) => rowToPost(r, labels)),
    hasMore: rows.length > limit,
  };
}

// 글 목록(전체·카테고리·태그)은 마지막으로 수정한 글이 맨 위 — updated_at desc (2026-10-14 사용자 지시).
// updated_at 은 posts 트리거가 저장할 때마다 갱신한다(db/schema.sql).
export async function getAllPosts(): Promise<Post[]> {
  const sb = supabaseServer();
  const labels = await categoryLabelMap();
  const { data, error } = await sb
    .from("posts")
    .select(POST_CARD_COLUMNS)
    .eq("status", "published")
    .order("updated_at", { ascending: false });
  if (error) throw error;
  return (data as PostRow[]).map((r) => rowToPost(r, labels));
}

// cache: generateMetadata 와 페이지가 같은 글을 읽으므로 본문을 두 번 받지 않게 묶는다.
export const getPostBySlug = cache(async (slug: string): Promise<Post | null> => {
  const sb = supabaseServer();
  const labels = await categoryLabelMap();
  const { data, error } = await sb
    .from("posts")
    .select("*") // body-ok: 상세 화면 본문
    .eq("slug", slug)
    .eq("status", "published")
    .maybeSingle();
  if (error) throw error;
  if (!data) return null;
  return rowToPost(data as PostRow, labels);
});

// OG 이미지처럼 제목·요약만 쓰는 곳용 — 본문을 받지 않는다.
export async function getPostCardBySlug(slug: string): Promise<Post | null> {
  const sb = supabaseServer();
  const labels = await categoryLabelMap();
  const { data, error } = await sb
    .from("posts")
    .select(POST_CARD_COLUMNS)
    .eq("slug", slug)
    .eq("status", "published")
    .maybeSingle();
  if (error) throw error;
  if (!data) return null;
  return rowToPost(data as unknown as PostRow, labels);
}

// 어드민 에디터용: status 필터 없음 (draft도 가져옴)
export async function getPostForEditor(slug: string): Promise<Post | null> {
  const sb = supabaseServer();
  const labels = await categoryLabelMap();
  const { data, error } = await sb
    .from("posts")
    .select("*") // body-ok: 에디터 본문
    .eq("slug", slug)
    .maybeSingle();
  if (error) throw error;
  if (!data) return null;
  return rowToPost(data as PostRow, labels);
}

export async function getAllCategoriesFlat(): Promise<
  { slug: string; label: string; parent_slug: string | null }[]
> {
  const sb = supabaseServer();
  const { data, error } = await sb
    .from("categories")
    .select("slug,label,parent_slug,sort_order")
    .order("sort_order");
  if (error) throw error;
  const rows = data ?? [];
  // 트리 순서로 평탄화: 최상위(정렬순) 바로 뒤에 그 자식들(정렬순).
  // sort_order는 '형제 그룹 내 순서'라 그룹별로 잘라야 정확하다(전역 정렬해도
  // 그룹 내 상대 순서는 보존되므로 마이그레이션 적용 전에도 안전).
  type Flat = { slug: string; label: string; parent_slug: string | null };
  const pick = (c: (typeof rows)[number]): Flat => ({
    slug: c.slug,
    label: c.label,
    parent_slug: c.parent_slug,
  });
  const out: Flat[] = [];
  for (const t of rows.filter((c) => !c.parent_slug)) {
    out.push(pick(t));
    for (const ch of rows.filter((c) => c.parent_slug === t.slug))
      out.push(pick(ch));
  }
  // 부모가 사라진 고아 자식도 누락 없이 뒤에 붙인다(방어)
  const seen = new Set(out.map((c) => c.slug));
  for (const c of rows) if (!seen.has(c.slug)) out.push(pick(c));
  return out;
}

export type AdminCategory = {
  slug: string;
  label: string;
  parent_slug: string | null;
  sort_order: number;
  postCount: number;
};

// 어드민 카테고리 관리용 — 전체 + 카테고리별 글 수(발행 기준).
export async function getCategoriesForAdmin(): Promise<AdminCategory[]> {
  const sb = supabaseServer();
  const [{ data: cats, error: e1 }, { data: posts, error: e2 }] = await Promise.all([
    sb.from("categories").select("slug,label,parent_slug,sort_order").order("sort_order"),
    sb.from("posts").select("category_slug").eq("status", "published"),
  ]);
  if (e1) throw e1;
  if (e2) throw e2;
  const counts = new Map<string, number>();
  for (const p of posts ?? []) {
    if (p.category_slug) counts.set(p.category_slug, (counts.get(p.category_slug) ?? 0) + 1);
  }
  return (cats ?? []).map((c) => ({
    slug: c.slug,
    label: c.label,
    parent_slug: c.parent_slug,
    sort_order: c.sort_order,
    postCount: counts.get(c.slug) ?? 0,
  }));
}

export async function getAllPostSlugs(): Promise<string[]> {
  const sb = supabaseServer();
  const { data, error } = await sb
    .from("posts")
    .select("slug")
    .eq("status", "published");
  if (error) throw error;
  return (data ?? []).map((r) => r.slug);
}

export async function getCategoryGroups(): Promise<CategoryGroup[]> {
  const sb = supabaseServer();
  const [{ data: cats, error: e1 }, { data: posts, error: e2 }] = await Promise.all([
    sb.from("categories").select("*").order("sort_order"),
    sb.from("posts").select("category_slug").eq("status", "published"),
  ]);
  if (e1) throw e1;
  if (e2) throw e2;

  // category_slug별 글 수
  const counts = new Map<string, number>();
  for (const p of posts ?? []) {
    if (!p.category_slug) continue;
    counts.set(p.category_slug, (counts.get(p.category_slug) ?? 0) + 1);
  }

  const rows = (cats as CategoryRow[]) ?? [];
  const parents = rows.filter((c) => c.parent_slug === null);
  const children = rows.filter((c) => c.parent_slug !== null);

  return parents.map((parent) => {
    const myChildren = children
      .filter((c) => c.parent_slug === parent.slug)
      .map((c) => ({
        slug: c.slug,
        label: c.label,
        count: counts.get(c.slug) ?? 0,
      }));
    const directCount = counts.get(parent.slug) ?? 0;
    const total = directCount + myChildren.reduce((a, c) => a + c.count, 0);
    return {
      slug: parent.slug,
      label: parent.label,
      count: total,
      expanded: myChildren.length > 0,
      children: myChildren,
    };
  });
}

// 같은 카테고리 + 태그 겹침 점수로 연관 글 추천.
export async function getRelatedPosts(post: Post, limit = 3): Promise<Post[]> {
  const sb = supabaseServer();
  const labels = await categoryLabelMap();
  const { data, error } = await sb
    .from("posts")
    .select(POST_CARD_COLUMNS)
    .eq("status", "published")
    .neq("slug", post.slug)
    .order("published_at", { ascending: false })
    .limit(50);
  if (error) throw error;

  const tagSet = new Set(post.tags);
  const scored = (data as PostRow[])
    .map((r) => {
      const sharedTags = (r.tags ?? []).filter((t) => tagSet.has(t)).length;
      const sameCat = r.category_slug && r.category_slug === post.categorySlug ? 1 : 0;
      return { row: r, score: sharedTags * 2 + sameCat };
    })
    .filter((x) => x.score > 0)
    .sort((a, b) => b.score - a.score)
    .slice(0, limit);

  return scored.map((x) => rowToPost(x.row, labels));
}

export async function getAllTags(): Promise<{ tag: string; count: number }[]> {
  const sb = supabaseServer();
  const { data, error } = await sb
    .from("posts")
    .select("tags")
    .eq("status", "published");
  if (error) throw error;
  const counts = new Map<string, number>();
  for (const row of data ?? []) {
    for (const t of (row.tags as string[]) ?? []) {
      counts.set(t, (counts.get(t) ?? 0) + 1);
    }
  }
  return [...counts.entries()]
    .map(([tag, count]) => ({ tag, count }))
    .sort((a, b) => b.count - a.count || a.tag.localeCompare(b.tag));
}

export async function getPostsByTag(tag: string): Promise<Post[]> {
  const sb = supabaseServer();
  const labels = await categoryLabelMap();
  const { data, error } = await sb
    .from("posts")
    .select(POST_CARD_COLUMNS)
    .eq("status", "published")
    .contains("tags", [tag])
    .order("updated_at", { ascending: false });
  if (error) throw error;
  return (data as PostRow[]).map((r) => rowToPost(r, labels));
}

export async function searchPosts(rawQuery: string): Promise<Post[]> {
  const q = rawQuery.trim();
  if (!q) return [];
  const sb = supabaseServer();
  const labels = await categoryLabelMap();

  // 1순위: pg_trgm 유사도 랭킹 RPC (0004 마이그레이션 후)
  const rpc = await sb.rpc("search_posts", { q });
  if (!rpc.error && rpc.data) {
    return (rpc.data as PostRow[]).map((r) => rowToPost(r, labels));
  }

  // 폴백: 단순 ILIKE (RPC 없을 때)
  // 다국어는 휴면이라 *_en 컬럼이 DB 에 없다. 참조하면 쿼리 자체가 터진다.
  // 값은 반드시 큰따옴표로 감싼다. 안 그러면 검색어의 쉼표·괄호가 or() 논리트리 파서를 깬다.
  const quote = (v: string) => `"${v.replace(/\\/g, "\\\\").replace(/"/g, '\\"')}"`;
  const pattern = quote(`%${q.replace(/[%_\\]/g, "\\$&")}%`);
  const { data, error } = await sb
    .from("posts")
    .select("*") // body-ok: 검색 스니펫에 본문 필요
    .eq("status", "published")
    .or(
      [
        `title.ilike.${pattern}`,
        `excerpt.ilike.${pattern}`,
        `body_md.ilike.${pattern}`,
        `tags.cs.{${quote(q)}}`,
      ].join(","),
    )
    .order("published_at", { ascending: false })
    .limit(50);
  if (error) throw error;
  return (data as PostRow[]).map((r) => rowToPost(r, labels));
}

export async function getCategoryBySlug(
  slug: string,
): Promise<{ slug: string; label: string; parent_slug: string | null } | null> {
  const sb = supabaseServer();
  const { data, error } = await sb
    .from("categories")
    .select("slug,label,parent_slug")
    .eq("slug", slug)
    .maybeSingle();
  if (error) throw error;
  return data ?? null;
}

// 어떤 카테고리에 속한 글들. slug가 부모면 자식 카테고리 글까지 포함.
export async function getPostsByCategorySlug(slug: string): Promise<Post[]> {
  const sb = supabaseServer();
  const labels = await categoryLabelMap();

  const { data: children } = await sb
    .from("categories")
    .select("slug")
    .eq("parent_slug", slug);
  const slugs = [slug, ...(children ?? []).map((c) => c.slug)];

  const { data, error } = await sb
    .from("posts")
    .select(POST_CARD_COLUMNS)
    .eq("status", "published")
    .in("category_slug", slugs)
    .order("updated_at", { ascending: false });
  if (error) throw error;
  return (data as PostRow[]).map((r) => rowToPost(r, labels));
}

// 시리즈 목록 (post 수 포함). series 테이블 없으면 [].
export type SeriesSummary = {
  slug: string;
  title: string;
  description: string | null;
  count: number;
  // 카드 표지용 앞 3편. 공개된 글만.
  preview: Post[];
  // 첫 편·마지막 편 발행일 (YYYY-MM-DD). 글이 없으면 null.
  firstAt: string | null;
  lastAt: string | null;
};

export async function getAllSeries(): Promise<SeriesSummary[]> {
  const sb = supabaseServer();
  const labels = await categoryLabelMap();
  try {
    const { data: series, error } = await sb
      .from("series")
      .select("slug,title,description")
      .order("created_at");
    if (error || !series) return [];
    const { data: posts } = await sb
      .from("posts")
      .select(POST_CARD_COLUMNS)
      .eq("status", "published")
      .not("series_slug", "is", null)
      .order("series_order", { ascending: true, nullsFirst: false });
    const bySeries = new Map<string, PostRow[]>();
    for (const p of (posts ?? []) as PostRow[]) {
      if (!p.series_slug) continue;
      const list = bySeries.get(p.series_slug) ?? [];
      list.push(p);
      bySeries.set(p.series_slug, list);
    }
    // 최근에 글이 올라온 시리즈가 위로 — 마지막 편 발행 시각 내림차순
    return series
      .map((s) => {
        const rows = bySeries.get(s.slug) ?? [];
        const dates = rows.map((r) => r.published_at).filter((d): d is string => !!d).sort();
        return {
          summary: {
            ...s,
            count: rows.length,
            preview: rows.slice(0, 3).map((r) => rowToPost(r, labels)),
            firstAt: dates[0]?.slice(0, 10) ?? null,
            lastAt: dates[dates.length - 1]?.slice(0, 10) ?? null,
          },
          latest: dates[dates.length - 1] ?? "",
        };
      })
      // 공개 글이 하나도 없는 시리즈(비공개로 돌린 옛 시리즈 등)는 목록에서 뺀다
      .filter((x) => x.summary.count > 0)
      .sort((a, b) => b.latest.localeCompare(a.latest))
      .map((x) => x.summary);
  } catch {
    return [];
  }
}

export async function getAllSeriesFlat(): Promise<{ slug: string; title: string }[]> {
  const sb = supabaseServer();
  try {
    const { data, error } = await sb.from("series").select("slug,title").order("created_at");
    if (error) return [];
    return data ?? [];
  } catch {
    return [];
  }
}

// 한 시리즈의 메타 + 정렬된 글 목록. 없으면 null.
export async function getSeriesContext(seriesSlug: string): Promise<SeriesContext | null> {
  const sb = supabaseServer();
  try {
    const { data: s, error } = await sb
      .from("series")
      .select("slug,title,description")
      .eq("slug", seriesSlug)
      .maybeSingle();
    if (error || !s) return null;
    const { data: posts } = await sb
      .from("posts")
      .select("slug,title,series_order")
      .eq("status", "published")
      .eq("series_slug", seriesSlug)
      .order("series_order", { ascending: true, nullsFirst: false });
    return {
      slug: s.slug,
      title: s.title,
      description: s.description,
      items: (posts ?? []).map((p) => ({
        slug: p.slug,
        title: p.title,
        order: p.series_order,
      })),
    };
  } catch {
    return null;
  }
}

export async function getSeriesPosts(seriesSlug: string): Promise<Post[]> {
  const sb = supabaseServer();
  const labels = await categoryLabelMap();
  try {
    const { data, error } = await sb
      .from("posts")
      .select(POST_CARD_COLUMNS)
      .eq("status", "published")
      .eq("series_slug", seriesSlug)
      .order("series_order", { ascending: true, nullsFirst: false });
    if (error) return [];
    return (data as PostRow[]).map((r) => rowToPost(r, labels));
  } catch {
    return [];
  }
}

// 0014_project_visibility 적용 전에는 visibility 컬럼이 없다. 그때는 필터를 뺀
// 질의로 한 번 더 시도해 사이트가 계속 뜨게 한다. 마이그레이션 후에는 첫 질의가
// 통과하므로 이 경로를 타지 않는다.
function isMissingColumn(error: { code?: string } | null): boolean {
  return error?.code === "42703";
}

export async function getProjects(): Promise<Project[]> {
  const sb = supabaseServer();
  const q = () => sb.from("projects").select("*").order("sort_order");
  let { data, error } = await q().eq("visibility", "published");
  if (error && isMissingColumn(error)) ({ data, error } = await q());
  if (error) throw error;
  return (data as ProjectRow[]).map(rowToProject);
}

// 어드민 미리보기는 draft 도 열어야 하므로 includeDrafts 로 필터를 푼다.
export async function getProjectBySlug(
  slug: string,
  includeDrafts = false,
): Promise<Project | null> {
  const sb = supabaseServer();
  const q = () => sb.from("projects").select("*").eq("slug", slug);
  let { data, error } = includeDrafts
    ? await q().maybeSingle()
    : await q().eq("visibility", "published").maybeSingle();
  if (error && isMissingColumn(error)) ({ data, error } = await q().maybeSingle());
  // 마이그레이션 전 slug 컬럼 부재 시 404 처리 (사이트는 계속 동작).
  if (error) return null;
  if (!data) return null;
  return rowToProject(data as ProjectRow);
}

export async function getAllProjectSlugs(): Promise<string[]> {
  const sb = supabaseServer();
  const q = () => sb.from("projects").select("slug");
  let { data, error } = await q().eq("visibility", "published");
  if (error && isMissingColumn(error)) ({ data, error } = await q());
  // 0005_project_detail 마이그레이션 적용 전에는 slug 컬럼이 없다.
  // 그 경우 빈 목록을 반환해 사이트 전체 빌드는 통과시키고,
  // /lab/[slug]는 마이그레이션 후 동작한다.
  if (error) return [];
  return (data as { slug: string }[]).map((r) => r.slug);
}

// 어드민 목록 — draft 를 위로 올리고, 그 안에서 sort_order 순.
export async function getAllProjectsForAdmin(): Promise<Project[]> {
  const sb = supabaseServer();
  const { data, error } = await sb.from("projects").select("*").order("sort_order");
  if (error) throw error;
  const all = (data as ProjectRow[]).map(rowToProject);
  return [
    ...all.filter((p) => p.visibility !== "published"),
    ...all.filter((p) => p.visibility === "published"),
  ];
}

// 어드민 대시보드용 집계
export async function getAdminStats(): Promise<{
  published: number;
  drafts: number;
}> {
  const sb = supabaseServer();
  const [{ count: published }, { count: drafts }] = await Promise.all([
    sb.from("posts").select("*", { count: "exact", head: true }).eq("status", "published"),
    sb.from("posts").select("*", { count: "exact", head: true }).eq("status", "draft"),
  ]);
  return { published: published ?? 0, drafts: drafts ?? 0 };
}

function monthStartIso(): string {
  const d = new Date();
  return new Date(d.getFullYear(), d.getMonth(), 1).toISOString();
}

// page_views 테이블이 아직 없으면(마이그레이션 전) null 반환.
export async function getViewStats(): Promise<{
  monthly: number | null;
  total: number | null;
  topPosts: { slug: string; title: string; views: number }[];
}> {
  const sb = supabaseServer();
  try {
    const [{ count: monthly, error: e1 }, { count: total, error: e2 }] = await Promise.all([
      sb
        .from("page_views")
        .select("*", { count: "exact", head: true })
        .gte("created_at", monthStartIso()),
      sb.from("page_views").select("*", { count: "exact", head: true }),
    ]);
    if (e1 || e2) return { monthly: null, total: null, topPosts: [] };

    const { data: rows } = await sb
      .from("page_views")
      .select("slug")
      .not("slug", "is", null)
      .gte("created_at", monthStartIso())
      .limit(5000);

    const counts = new Map<string, number>();
    for (const r of rows ?? []) {
      if (!r.slug) continue;
      counts.set(r.slug, (counts.get(r.slug) ?? 0) + 1);
    }
    const top = [...counts.entries()].sort((a, b) => b[1] - a[1]).slice(0, 5);

    let titles = new Map<string, string>();
    if (top.length > 0) {
      const { data: posts } = await sb
        .from("posts")
        .select("slug,title")
        .in("slug", top.map(([s]) => s));
      titles = new Map((posts ?? []).map((p) => [p.slug, p.title]));
    }

    return {
      monthly: monthly ?? 0,
      total: total ?? 0,
      topPosts: top.map(([slug, views]) => ({
        slug,
        title: titles.get(slug) ?? slug,
        views,
      })),
    };
  } catch {
    return { monthly: null, total: null, topPosts: [] };
  }
}

export async function getPostViews(slug: string): Promise<number | null> {
  const sb = supabaseServer();
  try {
    const { count, error } = await sb
      .from("page_views")
      .select("*", { count: "exact", head: true })
      .eq("slug", slug);
    if (error) return null;
    return count ?? 0;
  } catch {
    return null;
  }
}

export async function getRecentDrafts(limit = 6): Promise<
  { slug: string; title: string; status: "Draft" | "Published"; updated_at: string }[]
> {
  const sb = supabaseServer();
  const { data, error } = await sb
    .from("posts")
    .select("slug,title,status,updated_at")
    .order("updated_at", { ascending: false })
    .limit(limit);
  if (error) throw error;
  return (data ?? []).map((r) => ({
    slug: r.slug,
    title: r.title,
    status: r.status === "published" ? "Published" : "Draft",
    updated_at: r.updated_at,
  }));
}

export type AdminPostRow = {
  slug: string;
  title: string;
  status: "draft" | "published";
  // 독자에게 보이는 작성일(=published_at). draft 처럼 아직 발행 전이면 updated_at 으로 폴백.
  displayDate: string;
  category: string;
  isFeatured: boolean;
  thumbKind: ThumbKind;
  coverImage: string | null;
  aiStatus: "pending" | "processing" | "done" | "error" | null;
};

// 어드민 글 목록 — draft + published 전체, 공개 페이지와 동일하게 작성일(published_at) 기준 정렬.
// 마지막으로 수정한 글이 맨 위 — 발행 여부와 상관없이 updated_at desc (2026-10-14 사용자 지시).
// 각 글의 최신 ai_jobs 상태를 함께 매핑(테이블 없으면 null).
export async function getAllPostsForAdmin(): Promise<AdminPostRow[]> {
  const sb = supabaseServer();
  const labels = await categoryLabelMap();
  const { data, error } = await sb
    .from("posts")
    .select("slug,title,status,published_at,updated_at,category_slug,is_featured,thumb_kind,cover_image")
    .order("updated_at", { ascending: false });
  if (error) throw error;
  const rows = data ?? [];

  const aiBySlug = new Map<string, AdminPostRow["aiStatus"]>();
  try {
    const { data: jobs, error: jErr } = await sb
      .from("ai_jobs")
      .select("post_slug,status,created_at")
      .neq("type", "block_revise")
      .order("created_at", { ascending: false });
    if (!jErr) {
      for (const j of jobs ?? []) {
        if (j.post_slug && !aiBySlug.has(j.post_slug)) {
          aiBySlug.set(j.post_slug, j.status as AdminPostRow["aiStatus"]);
        }
      }
    }
  } catch {
    /* ai_jobs 마이그레이션 전이면 무시 */
  }

  const mapped: AdminPostRow[] = rows.map((r) => ({
    slug: r.slug,
    title: r.title,
    status: r.status === "published" ? "published" : "draft",
    displayDate: r.published_at ?? r.updated_at,
    category: r.category_slug ? labels.get(r.category_slug) ?? r.category_slug : "",
    isFeatured: r.is_featured,
    thumbKind: (r.thumb_kind as ThumbKind) ?? "a",
    coverImage: r.cover_image ?? null,
    aiStatus: aiBySlug.get(r.slug) ?? null,
  }));

  // 작성중(draft)인 글을 항상 상단에 배치하고, 그 안에서는 최신순으로 정렬
  return mapped.sort((a, b) => {
    if (a.status !== b.status) return a.status === "draft" ? -1 : 1;
    const da = a.displayDate ? new Date(a.displayDate).getTime() : 0;
    const db = b.displayDate ? new Date(b.displayDate).getTime() : 0;
    return db - da;
  });
}

// 어드민 태그 관리용 — draft 포함 전체에서 집계.
export async function getAllTagsForAdmin(): Promise<{ tag: string; count: number }[]> {
  const sb = supabaseServer();
  const { data, error } = await sb.from("posts").select("tags");
  if (error) throw error;
  const counts = new Map<string, number>();
  for (const row of data ?? []) {
    for (const t of (row.tags as string[]) ?? []) {
      counts.set(t, (counts.get(t) ?? 0) + 1);
    }
  }
  return [...counts.entries()]
    .map(([tag, count]) => ({ tag, count }))
    .sort((a, b) => b.count - a.count || a.tag.localeCompare(b.tag));
}

// 글별 조회수 표 (전체 + 이번 달). page_views 없으면 [].
export async function getPostViewTable(): Promise<
  { slug: string; title: string; total: number; monthly: number }[]
> {
  const sb = supabaseServer();
  try {
    const { data: views, error } = await sb
      .from("page_views")
      .select("slug,created_at")
      .not("slug", "is", null)
      .limit(50000);
    if (error || !views) return [];
    const since = monthStartIso();
    const total = new Map<string, number>();
    const monthly = new Map<string, number>();
    for (const v of views) {
      if (!v.slug) continue;
      total.set(v.slug, (total.get(v.slug) ?? 0) + 1);
      if (v.created_at >= since) monthly.set(v.slug, (monthly.get(v.slug) ?? 0) + 1);
    }
    const { data: posts } = await sb.from("posts").select("slug,title");
    const titles = new Map((posts ?? []).map((p) => [p.slug, p.title]));
    return [...total.entries()]
      .map(([slug, t]) => ({
        slug,
        title: titles.get(slug) ?? slug,
        total: t,
        monthly: monthly.get(slug) ?? 0,
      }))
      .sort((a, b) => b.total - a.total);
  } catch {
    return [];
  }
}

export type OpsInfo = {
  env: { key: string; set: boolean }[];
  db: boolean;
  counts: { published: number; drafts: number; categories: number; series: number };
  aiJobs: {
    available: boolean;
    recent: {
      id: number;
      type: string;
      post_slug: string | null;
      status: string;
      result: string | null;
      created_at: string;
    }[];
  };
};

// 설정 = 읽기 전용 운영 정보. 새 테이블 없음.
export async function getOpsInfo(): Promise<OpsInfo> {
  const sb = supabaseServer();
  const envKeys = [
    "NEXT_PUBLIC_SUPABASE_URL",
    "NEXT_PUBLIC_SUPABASE_PUBLISHABLE_KEY",
    "SUPABASE_SECRET_KEY",
    "ADMIN_PASSWORD",
    "NEXT_PUBLIC_SITE_URL",
    "NEXT_PUBLIC_GISCUS_REPO",
  ];
  const env = envKeys.map((key) => ({ key, set: !!process.env[key] }));

  let db = true;
  let published = 0;
  let drafts = 0;
  let categories = 0;
  let series = 0;
  try {
    const [p, d, c, s] = await Promise.all([
      sb.from("posts").select("*", { count: "exact", head: true }).eq("status", "published"),
      sb.from("posts").select("*", { count: "exact", head: true }).eq("status", "draft"),
      sb.from("categories").select("*", { count: "exact", head: true }),
      sb.from("series").select("*", { count: "exact", head: true }),
    ]);
    published = p.count ?? 0;
    drafts = d.count ?? 0;
    categories = c.count ?? 0;
    series = s.count ?? 0;
    if (p.error) db = false;
  } catch {
    db = false;
  }

  let aiAvailable = true;
  let recent: OpsInfo["aiJobs"]["recent"] = [];
  try {
    const { data, error } = await sb
      .from("ai_jobs")
      .select("id,type,post_slug,status,result,created_at")
      .order("created_at", { ascending: false })
      .limit(15);
    if (error) aiAvailable = false;
    else recent = data ?? [];
  } catch {
    aiAvailable = false;
  }

  return {
    env,
    db,
    counts: { published, drafts, categories, series },
    aiJobs: { available: aiAvailable, recent },
  };
}

// 지식 그래프용 트리 — 루트 → (상위 카테고리 →) 카테고리 → 발행 글.
// 글이 하나도 안 달린 카테고리는 빼서 빈 가지가 생기지 않게 한다.
export async function getPostGraph(): Promise<PostGraph> {
  const sb = supabaseServer();
  const [{ data: cats, error: e1 }, { data: posts, error: e2 }] = await Promise.all([
    sb.from("categories").select("slug,label,parent_slug,sort_order").order("sort_order"),
    sb
      .from("posts")
      .select("slug,title,category_slug")
      .eq("status", "published")
      .order("published_at", { ascending: false }),
  ]);
  if (e1) throw e1;
  if (e2) throw e2;

  const catRows = (cats as CategoryRow[]) ?? [];
  const postRows = (posts ?? []) as { slug: string; title: string; category_slug: string | null }[];
  const byCat = new Map(catRows.map((c) => [c.slug, c]));

  // 글이 실제로 달린 카테고리와, 거기까지 올라가는 부모들만 남긴다.
  const keep = new Set<string>();
  for (const p of postRows) {
    let cur = p.category_slug;
    while (cur && byCat.has(cur) && !keep.has(cur)) {
      keep.add(cur);
      cur = byCat.get(cur)!.parent_slug;
    }
  }

  const nodes: GraphNode[] = [
    { id: "root", label: SITE.name, kind: "root", href: "/posts" },
  ];
  const links: { source: string; target: string }[] = [];

  for (const c of catRows) {
    if (!keep.has(c.slug)) continue;
    nodes.push({
      id: `c:${c.slug}`,
      label: c.label,
      kind: "category",
      href: `/posts/c/${c.slug}`,
    });
    const parent = c.parent_slug && keep.has(c.parent_slug) ? `c:${c.parent_slug}` : "root";
    links.push({ source: parent, target: `c:${c.slug}` });
  }

  for (const p of postRows) {
    nodes.push({
      id: `p:${p.slug}`,
      label: p.title,
      kind: "post",
      href: `/posts/${p.slug}`,
      slug: p.slug,
    });
    const parent = p.category_slug && keep.has(p.category_slug) ? `c:${p.category_slug}` : "root";
    links.push({ source: parent, target: `p:${p.slug}` });
  }

  return { nodes, links };
}
