---
description: shadcn/ui component installation, organization, and usage standards for Next.js applications
globs:
  - "**/components/**/*.tsx"
  - "**/components/**/*.ts"
  - "**/components.json"
  - "**/package.json"
alwaysApply: true
---

# shadcn/ui Component Standards

Follow these standards when working with shadcn/ui components in Next.js applications.

## Component Installation

Install shadcn/ui components using npm only:

- **npm only**: Always use `npx shadcn@latest add <component>` - this uses npm under the hood
- **No manual installation**: Never manually copy component code from the shadcn website
- **Consistent installation**: Use the CLI tool to ensure proper configuration and dependencies

### Installation Examples

```bash
# ✅ Good: Using shadcn CLI (uses npm)
npx shadcn@latest add button
npx shadcn@latest add card
npx shadcn@latest add dialog

# ❌ Bad: Manual installation
# Copying code from shadcn website manually
```

## Component Organization

Organize components into logical folders based on their purpose and usage:

- **ui/**: Base shadcn/ui components (installed via CLI) - keep these as-is
- **common/**: Shared project-specific components used across multiple features
- **dashboard/**: Dashboard-specific components
- **login/**: Authentication and login-related components
- **features/**: Feature-specific components organized by domain

### Component Structure

```text
components/
├── ui/                    # shadcn/ui base components (installed via CLI)
│   ├── button.tsx
│   ├── card.tsx
│   ├── dialog.tsx
│   └── ...
├── common/                # Shared project components
│   ├── Header.tsx
│   ├── Footer.tsx
│   └── LoadingSpinner.tsx
├── dashboard/             # Dashboard-specific components
│   ├── DashboardCard.tsx
│   ├── StatsWidget.tsx
│   └── Navigation.tsx
├── login/                 # Authentication components
│   ├── LoginForm.tsx
│   ├── SignupForm.tsx
│   └── AuthGuard.tsx
└── features/              # Feature-specific components
    ├── users/
    │   ├── UserList.tsx
    │   └── UserCard.tsx
    └── products/
        ├── ProductGrid.tsx
        └── ProductCard.tsx
```

### Moving Components to Logical Folders

After installing shadcn/ui components, move them to appropriate folders when creating project-specific wrappers:

```tsx
// ✅ Good: Using shadcn component in project-specific component
// components/dashboard/DashboardCard.tsx
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card';
import { Button } from '@/components/ui/button';

export function DashboardCard({ title, children }: { title: string; children: React.ReactNode }) {
  return (
    <Card>
      <CardHeader>
        <CardTitle>{title}</CardTitle>
      </CardHeader>
      <CardContent>
        {children}
      </CardContent>
    </Card>
  );
}

// ✅ Good: Feature-specific component using shadcn components
// components/login/LoginForm.tsx
'use client';

import { Button } from '@/components/ui/button';
import { Input } from '@/components/ui/input';
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card';
import { useActionState } from 'react';
import { login } from '@/app/actions/auth';

export function LoginForm() {
  const [state, formAction, isPending] = useActionState(login, null);
  
  return (
    <Card className="w-full max-w-md">
      <CardHeader>
        <CardTitle>Login</CardTitle>
      </CardHeader>
      <CardContent>
        <form action={formAction}>
          <Input name="email" type="email" placeholder="Email" required />
          <Input name="password" type="password" placeholder="Password" required />
          <Button type="submit" disabled={isPending}>
            {isPending ? 'Logging in...' : 'Login'}
          </Button>
        </form>
      </CardContent>
    </Card>
  );
}
```

## Component Usage Patterns

Use shadcn/ui components as building blocks for project-specific components:

- **Composition**: Compose shadcn components to create project-specific components
- **Don't modify ui/**: Never modify components in `components/ui/` directly
- **Extend, don't edit**: Create wrapper components in logical folders instead
- **Reusability**: Build reusable components in `common/` when used across features

### Usage Examples

```tsx
// ✅ Good: Composing shadcn components
// components/common/DataTable.tsx
import { Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from '@/components/ui/table';
import { Card } from '@/components/ui/card';

export function DataTable<T>({ data, columns }: { data: T[]; columns: ColumnDef<T>[] }) {
  return (
    <Card>
      <Table>
        <TableHeader>
          <TableRow>
            {columns.map(col => (
              <TableHead key={col.id}>{col.header}</TableHead>
            ))}
          </TableRow>
        </TableHeader>
        <TableBody>
          {data.map((row, idx) => (
            <TableRow key={idx}>
              {columns.map(col => (
                <TableCell key={col.id}>{col.cell(row)}</TableCell>
              ))}
            </TableRow>
          ))}
        </TableBody>
      </Table>
    </Card>
  );
}

// ✅ Good: Feature-specific component
// components/dashboard/StatsCard.tsx
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card';
import { TrendingUp, TrendingDown } from 'lucide-react';

export function StatsCard({ 
  title, 
  value, 
  trend 
}: { 
  title: string; 
  value: string; 
  trend?: { value: number; isPositive: boolean } 
}) {
  return (
    <Card>
      <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
        <CardTitle className="text-sm font-medium">{title}</CardTitle>
        {trend && (
          trend.isPositive ? <TrendingUp className="h-4 w-4" /> : <TrendingDown className="h-4 w-4" />
        )}
      </CardHeader>
      <CardContent>
        <div className="text-2xl font-bold">{value}</div>
        {trend && (
          <p className="text-xs text-muted-foreground">
            {trend.isPositive ? '+' : ''}{trend.value}% from last month
          </p>
        )}
      </CardContent>
    </Card>
  );
}

// ❌ Bad: Modifying shadcn component directly
// components/ui/button.tsx - DON'T MODIFY THIS
// export function Button({ ... }) {
//   // Custom modifications here
// }
```

## Server vs Client Components

Follow Next.js App Router patterns when using shadcn components:

- **Server Components**: Use shadcn components in Server Components when they don't require interactivity
- **Client Components**: Mark components as `'use client'` only when they need interactivity, hooks, or browser APIs
- **Composition**: Compose server and client components appropriately

### Server/Client Component Examples

```tsx
// ✅ Good: Server Component using shadcn components
// app/dashboard/page.tsx
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card';
import { fetchDashboardData } from '@/lib/api/dashboard';

export default async function DashboardPage() {
  const data = await fetchDashboardData();
  
  return (
    <div className="grid gap-4 md:grid-cols-2 lg:grid-cols-4">
      {data.stats.map(stat => (
        <Card key={stat.id}>
          <CardHeader>
            <CardTitle>{stat.title}</CardTitle>
          </CardHeader>
          <CardContent>
            <p>{stat.value}</p>
          </CardContent>
        </Card>
      ))}
    </div>
  );
}

// ✅ Good: Client Component when interactivity needed
// components/dashboard/InteractiveCard.tsx
'use client';

import { Card, CardContent } from '@/components/ui/card';
import { Button } from '@/components/ui/button';
import { useState } from 'react';

export function InteractiveCard() {
  const [count, setCount] = useState(0);
  
  return (
    <Card>
      <CardContent className="pt-6">
        <p>Count: {count}</p>
        <Button onClick={() => setCount(count + 1)}>Increment</Button>
      </CardContent>
    </Card>
  );
}
```

## Styling and Theming

Use shadcn/ui's theming system properly:

- **CSS Variables**: Use CSS variables for theming (already configured in globals.css)
- **cn() utility**: Always use the `cn()` utility from `@/lib/utils` for className merging
- **Responsive**: Use Tailwind responsive classes, never fixed sizing
- **Dark mode**: Components automatically support dark mode via CSS variables

### Styling Examples

```tsx
// ✅ Good: Using cn() utility and responsive classes
import { cn } from '@/lib/utils';
import { Button } from '@/components/ui/button';

export function ResponsiveButton({ className, ...props }: ButtonProps) {
  return (
    <Button
      className={cn(
        'w-full sm:w-auto',
        'px-4 py-2',
        className
      )}
      {...props}
    />
  );
}

// ✅ Good: Conditional styling with cn()
import { cn } from '@/lib/utils';
import { Card } from '@/components/ui/card';

export function StatusCard({ status }: { status: 'active' | 'inactive' }) {
  return (
    <Card
      className={cn(
        'border-2',
        status === 'active' ? 'border-green-500' : 'border-gray-300'
      )}
    >
      {/* Content */}
    </Card>
  );
}

// ❌ Bad: Fixed sizing and manual className concatenation
<Button className="w-[200px] px-[20px] " + additionalClasses}>
```

## Icons

Use lucide-react for icons (configured in components.json):

- **Consistent icons**: Use lucide-react icons throughout the application
- **Import pattern**: Import icons from 'lucide-react'
- **Size consistency**: Use consistent icon sizes (h-4 w-4 for small, h-5 w-5 for medium, h-6 w-6 for large)

### Icon Examples

```tsx
// ✅ Good: Using lucide-react icons
import { User, Settings, LogOut } from 'lucide-react';
import { Button } from '@/components/ui/button';

export function UserMenu() {
  return (
    <div className="flex flex-col gap-2">
      <Button variant="ghost" className="justify-start">
        <User className="mr-2 h-4 w-4" />
        Profile
      </Button>
      <Button variant="ghost" className="justify-start">
        <Settings className="mr-2 h-4 w-4" />
        Settings
      </Button>
      <Button variant="ghost" className="justify-start">
        <LogOut className="mr-2 h-4 w-4" />
        Logout
      </Button>
    </div>
  );
}
```

## Form Components

Use shadcn form components with Next.js Server Actions:

- **Server Actions**: Use Server Actions for form submissions
- **useActionState**: Use `useActionState` hook for form state management
- **Form components**: Use shadcn Form components when available
- **Validation**: Implement proper validation on both client and server

### Form Examples

```tsx
// ✅ Good: Form with Server Action
// components/login/LoginForm.tsx
'use client';

import { useActionState } from 'react';
import { Button } from '@/components/ui/button';
import { Input } from '@/components/ui/input';
import { Label } from '@/components/ui/label';
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card';
import { login } from '@/app/actions/auth';

export function LoginForm() {
  const [state, formAction, isPending] = useActionState(login, null);
  
  return (
    <Card className="w-full max-w-md">
      <CardHeader>
        <CardTitle>Login</CardTitle>
      </CardHeader>
      <CardContent>
        <form action={formAction} className="space-y-4">
          <div className="space-y-2">
            <Label htmlFor="email">Email</Label>
            <Input id="email" name="email" type="email" required />
          </div>
          <div className="space-y-2">
            <Label htmlFor="password">Password</Label>
            <Input id="password" name="password" type="password" required />
          </div>
          {state?.error && (
            <p className="text-sm text-destructive">{state.error}</p>
          )}
          <Button type="submit" disabled={isPending} className="w-full">
            {isPending ? 'Logging in...' : 'Login'}
          </Button>
        </form>
      </CardContent>
    </Card>
  );
}
```

## Best Practices

- **Don't modify ui/**: Never directly modify components in `components/ui/` - they're installed via CLI
- **Compose components**: Build project-specific components by composing shadcn components
- **Type safety**: Use TypeScript types for all component props
- **Accessibility**: shadcn components are accessible by default - maintain accessibility when extending
- **Responsive**: Always use responsive Tailwind classes, never fixed pixel values
- **Consistent patterns**: Follow consistent patterns when creating project-specific components
- **Documentation**: Document complex component compositions and customizations
