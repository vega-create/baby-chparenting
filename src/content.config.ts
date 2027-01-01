import { defineCollection, z } from "astro:content";
import { glob } from "astro/loaders";

const blog = defineCollection({
  loader: glob({ pattern: "**/*.md", base: "./src/content/blog" }),
  schema: z.object({
    title: z.string(),
    description: z.string().optional(),
    publishDate: z.coerce.date(),
    lastReviewed: z.coerce.date().optional(),
    slug: z.string(),
    category: z
      .enum(["sleep", "names", "feeding", "gear", "development"])
      .optional(),
    tags: z.array(z.string()).optional().default([]),
    author: z.string().optional().default("Vega Lin"),
    authorUrl: z
      .string()
      .optional()
      .default("https://baby.chparenting.com/author/vega-lin/"),
    image: z.string().optional(),
    imageCredit: z.string().optional(),
    imageSourceType: z
      .enum(["stock", "author", "licensed"])
      .optional()
      .default("stock"),
    /** Free PDF shown as a box at the top of the article. Built by scripts/printables/make_forms.py */
    download: z
      .object({
        file: z.string().startsWith("/"),
        preview: z.string().startsWith("/"),
        title: z.string(),
        pages: z.number(),
        wide: z.boolean().optional().default(false),
        inside: z.array(z.string()).default([]),
      })
      .optional(),
    /** Amazon 商品卡；內文的 <div data-gear-slot></div> 是出現的位置 */
    gear: z.object({ heading: z.string(), asins: z.array(z.string()).min(1).max(4) }).optional(),
    draft: z.boolean().optional().default(false),
  }),
});

export const collections = { blog };
