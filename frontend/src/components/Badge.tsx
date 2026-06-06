import { Text, View } from "react-native";

type BadgeVariant =
  | "submitted"
  | "under_review"
  | "assigned"
  | "in_progress"
  | "fixed_by_staff"
  | "supervisor_review"
  | "closed"
  | "reopened"
  | "rework_required"
  | "low"
  | "medium"
  | "high"
  | "default";

const colors: Record<BadgeVariant, { bg: string; text: string }> = {
  submitted: { bg: "#FEF3C7", text: "#92400E" },
  under_review: { bg: "#FED7AA", text: "#9A3412" },
  assigned: { bg: "#DBEAFE", text: "#1E40AF" },
  in_progress: { bg: "#EDE9FE", text: "#5B21B6" },
  fixed_by_staff: { bg: "#CFFAFE", text: "#155E75" },
  supervisor_review: { bg: "#E0E7FF", text: "#3730A3" },
  closed: { bg: "#DCFCE7", text: "#166534" },
  reopened: { bg: "#FEE2E2", text: "#991B1B" },
  rework_required: { bg: "#FFE4E6", text: "#9F1239" },

  low: { bg: "#DCFCE7", text: "#166534" },
  medium: { bg: "#FFEDD5", text: "#9A3412" },
  high: { bg: "#FEE2E2", text: "#991B1B" },

  default: { bg: "#E5E7EB", text: "#374151" },
};

export function Badge({
  label,
  variant = "default",
}: {
  label: string;
  variant?: string | null;
}) {
  const safeVariant =
    variant && variant in colors ? (variant as BadgeVariant) : "default";

  return (
    <View
      style={{
        alignSelf: "flex-start",
        backgroundColor: colors[safeVariant].bg,
        paddingHorizontal: 10,
        paddingVertical: 4,
        borderRadius: 999,
      }}
    >
      <Text
        style={{
          color: colors[safeVariant].text,
          fontSize: 12,
          fontWeight: "700",
          textTransform: "capitalize",
        }}
      >
        {label.replaceAll("_", " ")}
      </Text>
    </View>
  );
}