{{ with .Site.GetPage (.Get 0) }}
{{ .RenderShortcodes }}
{{ else }}
{{ errorf "include: page %q not found at %s" ($.Get 0) $.Position }}
{{ end }}
