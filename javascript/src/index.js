import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class EpicGamesClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-epicgames-js/0.1.0" });
    this["achievements"] = (...args) => this.request("epicgames-achievements", ...args);
    this["addons"] = (...args) => this.request("epicgames-addons", ...args);
    this["bundle"] = (...args) => this.request("epicgames-bundle", ...args);
    this["bundles"] = (...args) => this.request("epicgames-bundles", ...args);
    this["catalogItem"] = (...args) => this.request("epicgames-catalog-item", ...args);
    this["categories"] = (...args) => this.request("epicgames-categories", ...args);
    this["category"] = (...args) => this.request("epicgames-category", ...args);
    this["country"] = (...args) => this.request("epicgames-country", ...args);
    this["event"] = (...args) => this.request("epicgames-event", ...args);
    this["events"] = (...args) => this.request("epicgames-events", ...args);
    this["externalSearch"] = (...args) => this.request("epicgames-external-search", ...args);
    this["freePromotions"] = (...args) => this.request("epicgames-free-promotions", ...args);
    this["namespace"] = (...args) => this.request("epicgames-namespace", ...args);
    this["news"] = (...args) => this.request("epicgames-news", ...args);
    this["offer"] = (...args) => this.request("epicgames-offer", ...args);
    this["productConfig"] = (...args) => this.request("epicgames-product-config", ...args);
    this["product"] = (...args) => this.request("epicgames-product", ...args);
    this["ratings"] = (...args) => this.request("epicgames-ratings", ...args);
    this["sale"] = (...args) => this.request("epicgames-sale", ...args);
    this["sales"] = (...args) => this.request("epicgames-sales", ...args);
    this["search"] = (...args) => this.request("epicgames-search", ...args);
    this["subItems"] = (...args) => this.request("epicgames-sub-items", ...args);
    this["tags"] = (...args) => this.request("epicgames-tags", ...args);
  }
}

export { EpicGamesClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.1.0";
export default EpicGamesClient;
