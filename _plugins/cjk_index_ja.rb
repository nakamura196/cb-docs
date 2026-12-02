# frozen_string_literal: true

# Japanese search with cjk_index (fork of cb-docs).
#
# The theme renders /assets/js/search-data.ja.json: every Japanese page split
# into sections, as plain text. After rendering, this hook indexes those same
# sections with cjk_index, so the refs of the index are the keys of that file
# and the search box can keep using it to show titles, links and excerpts.
#
# Writes:
#   assets/cjk-index/search.ja.json  the index (fields: title, content)
#   assets/cjk-index/cjk-index.js    the browser runtime, built from the same tables
#
# Needs a build outside Jekyll's safe mode (GitHub Actions, not the branch build).

require "cgi"
require "json"
require "cjk_index"
require "cjk_index/jekyll"

module CbDocsCJKIndex
  OUTPUT = "assets/cjk-index"
  SOURCE_URL = "/assets/js/search-data.ja.json"
  VARIANTS = %w[ja zh-safe].freeze

  ::Jekyll::Hooks.register :site, :post_render do |site|
    page = site.pages.find { |p| p.url == SOURCE_URL }
    next unless page

    sections = JSON.parse(page.output)
    normalizer = CJKIndex::Normalizer.new(tables: VARIANTS, base: site.source)
    builder = CJKIndex::Builder.new(fields: %w[title content], boosts: { "title" => 10 }, normalizer: normalizer)
    sections.each { |ref, doc| builder.add(ref, "title" => CGI.unescapeHTML(doc["title"].to_s), "content" => CGI.unescapeHTML(doc["content"].to_s)) }

    site.static_files << CJKIndex::Jekyll::GeneratedFile.new(site, OUTPUT, "search.ja.json", builder.to_json)
    site.static_files << CJKIndex::Jekyll::GeneratedFile.new(site, OUTPUT, "cjk-index.js",
                                                              CJKIndex::Runtime.source(normalizer: normalizer))
    ::Jekyll.logger.info "cjk_index:", "#{OUTPUT}/search.ja.json (#{builder.refs.length} sections)"
  end
end
