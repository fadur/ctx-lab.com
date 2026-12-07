# {{ .Title }}

{{ .Site.Title }} · {{ .Permalink }}

{{ replace .RawContent "](/" (printf "](%s" .Site.BaseURL) }}
