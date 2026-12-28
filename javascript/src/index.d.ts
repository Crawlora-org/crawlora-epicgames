import type {
  CrawloraGeneratedGroups,
  OperationId,
  OperationParamsMap,
  OperationRequestArgs,
  OperationResponseMap
} from "./types.js";

export type CrawloraParams = Record<string, unknown>;
export type CrawloraLogEvent = { event: string; [key: string]: unknown };
export interface CrawloraRequestContext { operationId: string; method: string; url: string; headers: Record<string, string> }
export type CrawloraBeforeRequest = (ctx: CrawloraRequestContext) => void | Promise<void>;
export type CrawloraAfterResponse = (operationId: string, status: number, headers: Record<string, string>, body: unknown) => unknown;

export interface CrawloraClientOptions {
  apiKey?: string;
  jwtToken?: string;
  baseUrl?: string;
  timeout?: number;
  retries?: number;
  retryDelay?: number;
  maxRetryDelay?: number;
  retryStatuses?: Iterable<number>;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
  onRetry?: (attempt: number, error: CrawloraError, delay: number) => void;
  requestId?: boolean;
  idempotencyKeys?: boolean;
  rateLimit?: number;
  maxConcurrency?: number;
  logger?: (event: CrawloraLogEvent) => void;
  beforeRequest?: CrawloraBeforeRequest | Iterable<CrawloraBeforeRequest>;
  afterResponse?: CrawloraAfterResponse | Iterable<CrawloraAfterResponse>;
  headers?: Record<string, string>;
  userAgent?: string | false;
  fetch?: typeof globalThis.fetch;
}

export interface CrawloraRequestOptions {
  headers?: Record<string, string>;
  responseType?: "auto" | "json" | "text" | "stream";
  timeout?: number;
  signal?: AbortSignal;
  retries?: number;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
}

export interface OperationDefinition {
  id: string; method: string; path: string; pathParams: string[];
  queryParams: Array<{ name: string; in?: "query"; collectionFormat?: string; type?: string; required?: boolean; enum?: string[] }>;
  formParams: Array<{ name: string; in?: "formData"; type?: string; required?: boolean; enum?: string[] }>;
  bodyParam?: string; bodyRequired?: boolean; consumes: string[]; produces: string[]; security: string[];
  paginatable?: boolean; cursorParams?: string[];
}

export class CrawloraError extends Error {
  status: number; code?: number; body: unknown; headers: Record<string, string>;
  response?: Response; cause?: unknown; retryable?: boolean; requestId?: string;
}
export class CrawloraClientError extends CrawloraError {}
export class CrawloraServerError extends CrawloraError {}
export class CrawloraNetworkError extends CrawloraError {}

export interface CrawloraPaginateOptions extends CrawloraRequestOptions {
  pageParam?: string; cursorParam?: string; nextCursor?: (page: unknown) => unknown;
  start?: unknown; step?: number; maxPages?: number;
}
export interface CrawloraPaginateItemsOptions extends CrawloraPaginateOptions {
  items?: (page: unknown) => Iterable<unknown>;
}

export class CrawloraClient {
  constructor(options?: CrawloraClientOptions);
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  paginate<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateOptions): AsyncGenerator<OperationResponseMap[I], void, unknown>;
  paginateItems<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateItemsOptions): AsyncGenerator<unknown, void, unknown>;
  [group: string]: unknown;
}
export interface CrawloraClient extends CrawloraGeneratedGroups {}

export class EpicGamesClient extends CrawloraClient {
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  achievements(params: OperationParamsMap["epicgames-achievements"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  addons(params: OperationParamsMap["epicgames-addons"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  bundle(params: OperationParamsMap["epicgames-bundle"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  bundles(params?: OperationParamsMap["epicgames-bundles"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  catalogItem(params: OperationParamsMap["epicgames-catalog-item"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  categories(params?: OperationParamsMap["epicgames-categories"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  category(params: OperationParamsMap["epicgames-category"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  country(params: OperationParamsMap["epicgames-country"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  event(params: OperationParamsMap["epicgames-event"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  events(params?: OperationParamsMap["epicgames-events"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  externalSearch(params: OperationParamsMap["epicgames-external-search"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  freePromotions(params?: OperationParamsMap["epicgames-free-promotions"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  namespace(params: OperationParamsMap["epicgames-namespace"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  news(params?: OperationParamsMap["epicgames-news"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  offer(params: OperationParamsMap["epicgames-offer"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  productConfig(params: OperationParamsMap["epicgames-product-config"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  product(params: OperationParamsMap["epicgames-product"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  ratings(params: OperationParamsMap["epicgames-ratings"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  sale(params: OperationParamsMap["epicgames-sale"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  sales(params?: OperationParamsMap["epicgames-sales"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  search(params?: OperationParamsMap["epicgames-search"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  subItems(params: OperationParamsMap["epicgames-sub-items"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  tags(params?: OperationParamsMap["epicgames-tags"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  achievements(params: OperationParamsMap["epicgames-achievements"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  addons(params: OperationParamsMap["epicgames-addons"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  bundle(params: OperationParamsMap["epicgames-bundle"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  bundles(params?: OperationParamsMap["epicgames-bundles"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  catalogItem(params: OperationParamsMap["epicgames-catalog-item"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  categories(params?: OperationParamsMap["epicgames-categories"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  category(params: OperationParamsMap["epicgames-category"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  country(params: OperationParamsMap["epicgames-country"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  event(params: OperationParamsMap["epicgames-event"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  events(params?: OperationParamsMap["epicgames-events"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  externalSearch(params: OperationParamsMap["epicgames-external-search"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  freePromotions(params?: OperationParamsMap["epicgames-free-promotions"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  namespace(params: OperationParamsMap["epicgames-namespace"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  news(params?: OperationParamsMap["epicgames-news"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  offer(params: OperationParamsMap["epicgames-offer"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  productConfig(params: OperationParamsMap["epicgames-product-config"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  product(params: OperationParamsMap["epicgames-product"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  ratings(params: OperationParamsMap["epicgames-ratings"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  sale(params: OperationParamsMap["epicgames-sale"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  sales(params?: OperationParamsMap["epicgames-sales"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  search(params?: OperationParamsMap["epicgames-search"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  subItems(params: OperationParamsMap["epicgames-sub-items"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  tags(params?: OperationParamsMap["epicgames-tags"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;

  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  achievements(...args: OperationRequestArgs<"epicgames-achievements">): Promise<OperationResponseMap["epicgames-achievements"]>;
  addons(...args: OperationRequestArgs<"epicgames-addons">): Promise<OperationResponseMap["epicgames-addons"]>;
  bundle(...args: OperationRequestArgs<"epicgames-bundle">): Promise<OperationResponseMap["epicgames-bundle"]>;
  bundles(...args: OperationRequestArgs<"epicgames-bundles">): Promise<OperationResponseMap["epicgames-bundles"]>;
  catalogItem(...args: OperationRequestArgs<"epicgames-catalog-item">): Promise<OperationResponseMap["epicgames-catalog-item"]>;
  categories(...args: OperationRequestArgs<"epicgames-categories">): Promise<OperationResponseMap["epicgames-categories"]>;
  category(...args: OperationRequestArgs<"epicgames-category">): Promise<OperationResponseMap["epicgames-category"]>;
  country(...args: OperationRequestArgs<"epicgames-country">): Promise<OperationResponseMap["epicgames-country"]>;
  event(...args: OperationRequestArgs<"epicgames-event">): Promise<OperationResponseMap["epicgames-event"]>;
  events(...args: OperationRequestArgs<"epicgames-events">): Promise<OperationResponseMap["epicgames-events"]>;
  externalSearch(...args: OperationRequestArgs<"epicgames-external-search">): Promise<OperationResponseMap["epicgames-external-search"]>;
  freePromotions(...args: OperationRequestArgs<"epicgames-free-promotions">): Promise<OperationResponseMap["epicgames-free-promotions"]>;
  namespace(...args: OperationRequestArgs<"epicgames-namespace">): Promise<OperationResponseMap["epicgames-namespace"]>;
  news(...args: OperationRequestArgs<"epicgames-news">): Promise<OperationResponseMap["epicgames-news"]>;
  offer(...args: OperationRequestArgs<"epicgames-offer">): Promise<OperationResponseMap["epicgames-offer"]>;
  productConfig(...args: OperationRequestArgs<"epicgames-product-config">): Promise<OperationResponseMap["epicgames-product-config"]>;
  product(...args: OperationRequestArgs<"epicgames-product">): Promise<OperationResponseMap["epicgames-product"]>;
  ratings(...args: OperationRequestArgs<"epicgames-ratings">): Promise<OperationResponseMap["epicgames-ratings"]>;
  sale(...args: OperationRequestArgs<"epicgames-sale">): Promise<OperationResponseMap["epicgames-sale"]>;
  sales(...args: OperationRequestArgs<"epicgames-sales">): Promise<OperationResponseMap["epicgames-sales"]>;
  search(...args: OperationRequestArgs<"epicgames-search">): Promise<OperationResponseMap["epicgames-search"]>;
  subItems(...args: OperationRequestArgs<"epicgames-sub-items">): Promise<OperationResponseMap["epicgames-sub-items"]>;
  tags(...args: OperationRequestArgs<"epicgames-tags">): Promise<OperationResponseMap["epicgames-tags"]>;
}
export { EpicGamesClient as Client };
export const operations: Record<string, OperationDefinition>;
export const groups: Record<string, Record<string, string>>;
export const operationCount: number;
export const OperationIds: Readonly<Record<string, OperationId>>;
export const VERSION: string;
export * from "./types.js";
export default EpicGamesClient;
