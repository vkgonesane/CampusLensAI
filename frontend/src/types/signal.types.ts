export interface CampusSignal {
  id: number;
  title: string;
  description: string;

  category?: string | null;
  location_name?: string | null;
  latitude?: number | null;
  longitude?: number | null;

  status: string;
  priority?: string | null;
  department?: string | null;
  suggested_department?: string | null;

  created_by?: number | null;
  assigned_staff_id?: number | null;
  supervisor_id?: number | null;

  resolution_note?: string | null;
  supervisor_note?: string | null;

  reopen_count?: number;
  reopen_reason?: string | null;

  ai_category?: string | null;
  ai_sentiment?: string | null;
  ai_priority?: string | null;
  ai_summary?: string | null;

  duplicate_score?: number | null;
  hotspot_score?: number | null;

  sla_due_at?: string | null;
  sla_breached?: boolean;
  escalated_at?: string | null;
}

export interface CreateSignalRequest {
  title: string;
  description: string;
  category?: string;
  location_name?: string;
  latitude?: number;
  longitude?: number;
}