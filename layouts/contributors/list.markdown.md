# {{ .Title }}

{{ .Site.Title }} · {{ .Permalink }}
{{ range partial "contributors.html" . }}
## {{ .name }}

{{ .bio }}
{{ end }}
