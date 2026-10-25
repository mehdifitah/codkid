$word = New-Object -ComObject Word.Application
$word.Visible = $false

$ch12 = "C:\Users\user\Downloads\editrerpot\CodeKid_Chapters_1_2_Professor_Corrected.docx"
$ch3 = "C:\codkid\CodeKid_Chapter_3_Updated.docx"
$outDocx = "C:\codkid\CodeKid_Chapters_1_to_3_Final_Report.docx"
$outPdf = "C:\codkid\CodeKid_Chapters_1_to_3_Final_Report.pdf"

Write-Host "Opening Chapters 1 and 2: $ch12"
$doc = $word.Documents.Open($ch12)

Write-Host "Navigating to end of document..."
$range = $doc.Content
$range.Collapse(0) # wdCollapseEnd

Write-Host "Inserting page break..."
$range.InsertBreak(7) # wdPageBreak

Write-Host "Inserting Chapter 3: $ch3"
$range.InsertFile($ch3)

Write-Host "Saving merged DOCX to: $outDocx"
$doc.SaveAs([ref]$outDocx, [ref]16) # wdFormatDocumentDefault

Write-Host "Exporting to PDF: $outPdf"
try {
    $doc.SaveAs([ref]$outPdf, [ref]17) # wdFormatPDF
    Write-Host "PDF EXPORT SUCCESSFUL!"
} catch {
    Write-Host "PDF EXPORT ERROR: $($_.Exception.Message)"
}

$doc.Close([ref]0)
$word.Quit()

Write-Host "Copying deliverables to evidence folder..."
Copy-Item $outDocx "C:\codkid\CodeKid_Final_Verified_Evidence\CodeKid_Chapters_1_to_3_Final_Report.docx" -Force
Copy-Item $outPdf "C:\codkid\CodeKid_Final_Verified_Evidence\CodeKid_Chapters_1_to_3_Final_Report.pdf" -Force

Write-Host "All reports generated successfully!"
