import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class AmazonClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-amazon-js/0.2.0" });
    this["charts"] = (...args) => this.request("amazon-charts", ...args);
    this["chartsCategories"] = (...args) => this.request("amazon-charts-categories", ...args);
    this["deals"] = (...args) => this.request("amazon-deals", ...args);
    this["product"] = (...args) => this.request("amazon-product", ...args);
    this["productOffers"] = (...args) => this.request("amazon-product-offers", ...args);
    this["search"] = (...args) => this.request("amazon-search", ...args);
    this["searchDepartments"] = (...args) => this.request("amazon-search-departments", ...args);
    this["searchFilters"] = (...args) => this.request("amazon-search-filters", ...args);
    this["seller"] = (...args) => this.request("amazon-seller", ...args);
    this["sellerFeedback"] = (...args) => this.request("amazon-seller-feedback", ...args);
    this["suggest"] = (...args) => this.request("amazon-suggest", ...args);
  }
}

export { AmazonClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.2.0";
export default AmazonClient;
