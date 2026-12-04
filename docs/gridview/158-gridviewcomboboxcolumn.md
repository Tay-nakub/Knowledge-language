---
title: "GridViewComboBoxColumn พิมพ์ค่าใหม่ได้ถ้าไม่มีในรายการ"
category: gridview
tags: ["ComboBoxColumn", "DropDownStyle"]
aliases: ["report", "รายงาน", "crystal", "rpt", "print", "ปริ้น"]
languages: ["csharp"]
source_rows: ["3.0"]
---

# GridViewComboBoxColumn พิมพ์ค่าใหม่ได้ถ้าไม่มีในรายการ

Grid view Combocolumn
ถ้าไม่มี ใน List ให้เลือก สามารถ Key เพิ่มได้

```csharp
private void LoadUnitofMeasure()
{
    //string re = "";
    try
    {

        //var G = (from a in dbclass.getDb._24_Unitsofmeasure_Select("") select a).ToList();
        ////gvTransferEqu.Columns["Type/Name"].DataSource = G;
        //GridViewMultiComboBoxColumn Comcol = (GridViewMultiComboBoxColumn)dgvData.Columns["dgvUnitofMeasure"];
        //Comcol.DataSource = G;
        //Comcol.DisplayMember = "UnitofMeasure";
        //Comcol.DropDownStyle = RadDropDownStyle.DropDownList;

        GridViewComboBoxColumn comboColumn = (GridViewComboBoxColumn)dgvData.Columns["dgvUnitofMeasure"];
        var G = (from a in dbclass.getDb._24_Unitsofmeasure_Select("") select a).ToList();
        //comboColumn.DataSource = new String[] { "Mobile", "Business", "Fax" };
        ////set the FieldName - the column will retrieve the value from "Phone" column in the data table
        //comboColumn.FieldName = "Phone";
        ////add the column to the grid
        //dgvData.Columns.Add(comboColumn);

        List<string> aaa = new List<string>();
        aaa.AddRange(G.Select(o => o.UnitofMeasure));
        comboColumn.DataSource = aaa;

        //comboColumn.DataSource = G;
        //comboColumn.DisplayMember = "UnitofMeasure";
        //comboColumn.DropDownStyle = RadDropDownStyle.DropDown;

    }
    catch (Exception ex) { dbclass.Error(ex.Message); dbclass.getDb.A00_ErrorLog("CreatePR", ex.ToString(), ConnectDB.ConnectDB.user); }
    //return re;
}

//------------------------------
private void dgvData_EditorRequired(object sender, EditorRequiredEventArgs e)
      {
          GridViewEditManager manager = sender as GridViewEditManager;
          // Assigning DropDownListAddEditor to the right column
          if (manager.GridViewElement.CurrentColumn.Name == "dgvUnitofMeasure1")
          {
              DropDownListAddEditor editor = new DropDownListAddEditor();
              editor.InputValueNotFound += new DropDownListAddEditor.InputValueNotFoundHandler(DropDownListAddEditor_InputValueNotFound);
              e.Editor = editor;
          }
      }
private void DropDownListAddEditor_InputValueNotFound(object sender, DropDownListAddEditor.InputValueNotFoundArgs e)
{
    try
    {
        if (!string.IsNullOrEmpty(e.Text))
        {
            List<string> values = e.EditorElement.DataSource as List<string>;
            if (values == null)
            {
                List<string> aa = new List<string>();
                e.EditorElement.DataSource = aa;
                values = e.EditorElement.DataSource as List<string>;
            }
            values.Add(e.Text);
            e.Value = e.Text;
            e.ValueAdded = true;
        }
    }
    catch (Exception ex) { dbclass.Warning(ex.ToString()); }
}

//-----------------------------
internal class DropDownListAddEditor :
            RadDropDownListEditor
{
    protected GridDataCellElement cell;
    protected InputValueNotFoundArgs e;
    /// <summary>
    /// Event handler for missing values in item list of editor
    /// </summary>
    /// <param name="sender">Event source of type DropDownListAddEditor</param>
    /// <param name="e">Event arguments</param>
    public delegate void InputValueNotFoundHandler(object sender,
                                                   InputValueNotFoundArgs e);
    /// <summary>
    /// Event for missing values in item list of editor
    /// </summary>
    public event InputValueNotFoundHandler InputValueNotFound;
    /// <summary>
    /// Constructor
    /// </summary>
    public DropDownListAddEditor() :
        base()
    {
        // Nothing to do
    }
    public override bool EndEdit()
    {
        RadDropDownListEditorElement element = this.EditorElement as RadDropDownListEditorElement;
        string text = element.Text;
        RadListDataItem item = null;
        foreach (RadListDataItem entry in element.Items)
        {
            if (entry.Text == text)
            {
                item = entry;
                break;
            }
        }
        if ((item == null) &&
           (InputValueNotFound != null))
        {
            // Get cell for handling CellEndEdit event
            this.cell = (this.EditorManager as GridViewEditManager).GridViewElement.CurrentCell;
            // Add event handling for setting value to cell
            (this.OwnerElement as GridComboBoxCellElement).GridControl.CellEndEdit += new GridViewCellEventHandler(OnCellEndEdit);
            this.e = new InputValueNotFoundArgs(element);
            this.InputValueNotFound(this,
                                    this.e);
        }
        return base.EndEdit();
    }
    /// <summary>
    /// Puts added value into cell value
    /// </summary>
    /// <param name="sender">Event source of type GridViewEditManager</param>
    /// <param name="e">Event arguments</param>
    /// <remarks>Connected to GridView event CellEndEdit</remarks>
    protected void OnCellEndEdit(object sender,
                                 GridViewCellEventArgs e)
    {
        if (this.e != null)
        {
            // Handle only added value, others by default handling of grid
            if ((this.cell == (sender as GridViewEditManager).GridViewElement.CurrentCell) &&
                this.e.ValueAdded)
            {
                e.Row.Cells[e.ColumnIndex].Value = this.e.Value;
            }
            this.e = null;
        }
    }
    /// <summary>
    /// Event arguments for InputValueNotFound
    /// </summary>
    public class InputValueNotFoundArgs :
                     EventArgs
    {
        /// <summary>
        /// Constructor
        /// </summary>
        /// <param name="editorElement">Editor assiciated element</param>
        internal protected InputValueNotFoundArgs(RadDropDownListEditorElement editorElement)
        {
            this.EditorElement = editorElement;
            this.Text = editorElement.Text;
        }
        /// <summary>
        /// Editor associated element
        /// </summary>
        public RadDropDownListEditorElement EditorElement { get; protected set; }
        /// <summary>
        /// Input text with no match in drop down list
        /// </summary>
        public string Text { get; protected set; }
        /// <summary>
        /// Text related missing value
        /// </summary>
        /// <remarks>Has to be set during event processing</remarks>
        /// <seealso cref="ValueAdded"/>
        public object Value { get; set; }
        /// <summary>
        /// Missing value added
        /// </summary>
        /// <remarks>Set also the Value property</remarks>
        public bool ValueAdded { get; set; }
    }
}
```
