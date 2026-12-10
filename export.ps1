$ErrorActionPreference = 'Stop'
if (!(Test-Path -LiteralPath draft.svg -PathType Leaf)) { throw 'Missing draft.svg' }
$tmp = New-Item -ItemType Directory -Path ('.export-' + [guid]::NewGuid().ToString('N'))
function Export-Checked($name, $options) {
    $out = Join-Path $tmp.FullName $name
    & inkscape.com @options "--export-filename=$out"
    if ($LASTEXITCODE -ne 0 -or !(Test-Path -LiteralPath $out) -or (Get-Item -LiteralPath $out).Length -eq 0) {
        throw "Export failed: $name"
    }
}
Export-Checked 'poster.svg' @('draft.svg','--actions=select-by-id:bar1;object-set-property:fill,#BE4822')
$svg = Join-Path $tmp.FullName 'poster.svg'
Export-Checked 'poster.png' @($svg,'--export-area-page','--export-width=1800')
Export-Checked 'poster.pdf' @($svg,'--export-area-page')
foreach ($name in 'poster.svg','poster.png','poster.pdf') {
    Copy-Item -LiteralPath (Join-Path $tmp.FullName $name) -Destination $name -Force
}
