# {{ .Title }}

{{ .Date.Format "January 2, 2006" }}{{ with .Params.author }} · {{ . }}{{ end }} · {{ .Permalink }}
{{ with .Params.description }}
> {{ . }}
{{ end }}
{{ replace .RawContent "](/" (printf "](%s" .Site.BaseURL) }}
