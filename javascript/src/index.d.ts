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

export class AmazonClient extends CrawloraClient {
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  charts(params: OperationParamsMap["amazon-charts"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  chartsCategories(params: OperationParamsMap["amazon-charts-categories"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  deals(params?: OperationParamsMap["amazon-deals"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  product(params: OperationParamsMap["amazon-product"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  productOffers(params: OperationParamsMap["amazon-product-offers"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  search(params?: OperationParamsMap["amazon-search"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  searchDepartments(params?: OperationParamsMap["amazon-search-departments"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  searchFilters(params?: OperationParamsMap["amazon-search-filters"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  seller(params: OperationParamsMap["amazon-seller"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  sellerFeedback(params: OperationParamsMap["amazon-seller-feedback"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  suggest(params: OperationParamsMap["amazon-suggest"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  charts(params: OperationParamsMap["amazon-charts"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  chartsCategories(params: OperationParamsMap["amazon-charts-categories"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  deals(params?: OperationParamsMap["amazon-deals"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  product(params: OperationParamsMap["amazon-product"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  productOffers(params: OperationParamsMap["amazon-product-offers"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  search(params?: OperationParamsMap["amazon-search"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  searchDepartments(params?: OperationParamsMap["amazon-search-departments"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  searchFilters(params?: OperationParamsMap["amazon-search-filters"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  seller(params: OperationParamsMap["amazon-seller"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  sellerFeedback(params: OperationParamsMap["amazon-seller-feedback"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  suggest(params: OperationParamsMap["amazon-suggest"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;

  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  charts(...args: OperationRequestArgs<"amazon-charts">): Promise<OperationResponseMap["amazon-charts"]>;
  chartsCategories(...args: OperationRequestArgs<"amazon-charts-categories">): Promise<OperationResponseMap["amazon-charts-categories"]>;
  deals(...args: OperationRequestArgs<"amazon-deals">): Promise<OperationResponseMap["amazon-deals"]>;
  product(...args: OperationRequestArgs<"amazon-product">): Promise<OperationResponseMap["amazon-product"]>;
  productOffers(...args: OperationRequestArgs<"amazon-product-offers">): Promise<OperationResponseMap["amazon-product-offers"]>;
  search(...args: OperationRequestArgs<"amazon-search">): Promise<OperationResponseMap["amazon-search"]>;
  searchDepartments(...args: OperationRequestArgs<"amazon-search-departments">): Promise<OperationResponseMap["amazon-search-departments"]>;
  searchFilters(...args: OperationRequestArgs<"amazon-search-filters">): Promise<OperationResponseMap["amazon-search-filters"]>;
  seller(...args: OperationRequestArgs<"amazon-seller">): Promise<OperationResponseMap["amazon-seller"]>;
  sellerFeedback(...args: OperationRequestArgs<"amazon-seller-feedback">): Promise<OperationResponseMap["amazon-seller-feedback"]>;
  suggest(...args: OperationRequestArgs<"amazon-suggest">): Promise<OperationResponseMap["amazon-suggest"]>;
}
export { AmazonClient as Client };
export const operations: Record<string, OperationDefinition>;
export const groups: Record<string, Record<string, string>>;
export const operationCount: number;
export const OperationIds: Readonly<Record<string, OperationId>>;
export const VERSION: string;
export * from "./types.js";
export default AmazonClient;
