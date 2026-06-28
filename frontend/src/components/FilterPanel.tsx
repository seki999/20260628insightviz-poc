import { Filters, SalesRecord } from "../types";

interface FilterPanelProps {
  records: SalesRecord[];
  filters: Filters;
  onChange: (filters: Filters) => void;
}

function uniqueValues(records: SalesRecord[], key: keyof SalesRecord) {
  // データから選択肢を作ることで、サンプルデータ変更時も UI を自動追従させる。
  return ["All", ...Array.from(new Set(records.map((record) => String(record[key])))).sort()];
}

export function FilterPanel({ records, filters, onChange }: FilterPanelProps) {
  // 地域・部門・カテゴリの 3 軸を同じ select UI で扱う。
  const options = {
    region: uniqueValues(records, "region"),
    department: uniqueValues(records, "department"),
    category: uniqueValues(records, "category"),
  };

  return (
    <div className="filter-panel" aria-label="Dashboard filters">
      {(["region", "department", "category"] as const).map((key) => (
        <label key={key}>
          <span>{key}</span>
          <select value={filters[key]} onChange={(event) => onChange({ ...filters, [key]: event.target.value })}>
            {options[key].map((value) => (
              <option key={value} value={value}>
                {value}
              </option>
            ))}
          </select>
        </label>
      ))}
    </div>
  );
}
