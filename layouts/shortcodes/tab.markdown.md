{{/* The testing guide uses Markdown-style tabs, whose .Inner Hugo renders as HTML.
     Recover the original Markdown so commands and version boundaries stay readable. */}}
{{ $header := .Get "header" }}
{{ $open := printf "{{%% tab header=%q %%}}" $header }}
{{ $parts := split .Page.RawContent $open }}
{{ if ne (len $parts) 2 }}
  {{ errorf "Cannot extract Markdown for tab %q at %s" $header .Position }}
{{ end }}
{{ $contents := split (index $parts 1) "{{% /tab %}}" }}
{{ if lt (len $contents) 2 }}
  {{ errorf "Cannot find end of Markdown tab %q at %s" $header .Position }}
{{ end }}
{{ $body := index $contents 0 }}
### {{ $header }}

{{ $body | strings.TrimSpace }}


**End of {{ $header }} content.**
