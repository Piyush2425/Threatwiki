Param(
    [ValidateSet("build", "serve")]
    [string]$Command = "build"
)

if ($Command -eq "serve") {
    mkdocs serve
} else {
    mkdocs build
}
