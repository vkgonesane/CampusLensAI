export type SignalStatus =
  | "submitted"
  | "under_review"
  | "assigned"
  | "in_progress"
  | "fixed_by_staff"
  | "supervisor_review"
  | "closed"
  | "reopened"
  | "rework_required";

export type CampusSignal = {
  id: number;
  title: string;
  description: string;
  category?: string | null;
  location_name?: string | null;
  latitude?: number | null;
  longitude?: number | null;
  status: SignalStatus;
  priority?: string | null;
  department?: string | null;
  assigned_staff_id?: number | null;
  supervisor_id?: number | null;
  ai_category?: string | null;
  ai_sentiment?: string | null;
  ai_priority?: string | null;
  ai_summary?: string | null;
  duplicate_score?: number | null;
  hotspot_score?: number | null;
  sla_due_at?: string | null;
  sla_breached?: boolean;
  escalated_at?: string | null;
};

export type CreateSignalRequest = {
  title: string;
  description: string;
  category?: string;
  location_name?: string;
  latitude?: number;
  longitude?: number;
};