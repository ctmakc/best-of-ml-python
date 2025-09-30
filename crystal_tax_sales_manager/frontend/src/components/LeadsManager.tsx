import React, { useEffect, useState } from 'react';
import {
  Box,
  Paper,
  Typography,
  Button,
  Chip,
  Dialog,
  DialogTitle,
  DialogContent,
  DialogActions,
  TextField,
  MenuItem,
  IconButton,
  Tooltip,
} from '@mui/material';
import {
  DataGrid,
  GridColDef,
  GridRenderCellParams,
} from '@mui/x-data-grid';
import {
  Add as AddIcon,
  Edit as EditIcon,
  Email as EmailIcon,
  Phone as PhoneIcon,
  Star as StarIcon,
} from '@mui/icons-material';
import axios from 'axios';

const API_URL = 'http://localhost:8000/api';

interface Lead {
  id: string;
  first_name: string;
  last_name: string;
  email: string;
  phone?: string;
  company?: string;
  position?: string;
  source: string;
  status: string;
  score: number;
  created_at?: string;
  last_contact?: string;
}

const LeadsManager: React.FC = () => {
  const [leads, setLeads] = useState<Lead[]>([]);
  const [loading, setLoading] = useState(true);
  const [openDialog, setOpenDialog] = useState(false);
  const [selectedLead, setSelectedLead] = useState<Lead | null>(null);

  useEffect(() => {
    fetchLeads();
  }, []);

  const fetchLeads = async () => {
    try {
      const response = await axios.get(`${API_URL}/leads`);
      setLeads(response.data);
      setLoading(false);
    } catch (error) {
      console.error('Error fetching leads:', error);
      // Mock data for demo
      setLeads([
        {
          id: '1',
          first_name: 'Алексей',
          last_name: 'Иванов',
          email: 'alexey@example.com',
          phone: '+7 900 123-45-67',
          company: 'Crypto Trading LLC',
          position: 'CEO',
          source: 'website',
          status: 'qualified',
          score: 85,
          created_at: '2024-01-15',
          last_contact: '2024-01-20',
        },
        {
          id: '2',
          first_name: 'Мария',
          last_name: 'Петрова',
          email: 'maria@example.com',
          phone: '+7 900 234-56-78',
          company: 'BlockChain Invest',
          position: 'CFO',
          source: 'referral',
          status: 'proposal',
          score: 92,
          created_at: '2024-01-10',
          last_contact: '2024-01-22',
        },
        {
          id: '3',
          first_name: 'Дмитрий',
          last_name: 'Сидоров',
          email: 'dmitry@example.com',
          company: 'Crypto Fund',
          source: 'social_media',
          status: 'new',
          score: 45,
          created_at: '2024-01-25',
        },
      ]);
      setLoading(false);
    }
  };

  const handleOpenDialog = (lead?: Lead) => {
    setSelectedLead(lead || null);
    setOpenDialog(true);
  };

  const handleCloseDialog = () => {
    setOpenDialog(false);
    setSelectedLead(null);
  };

  const handleSaveLead = async () => {
    // Implement save logic
    handleCloseDialog();
    fetchLeads();
  };

  const getStatusColor = (status: string) => {
    const colors: { [key: string]: any } = {
      new: 'default',
      contacted: 'info',
      qualified: 'primary',
      proposal: 'warning',
      negotiation: 'secondary',
      closed_won: 'success',
      closed_lost: 'error',
    };
    return colors[status] || 'default';
  };

  const getScoreColor = (score: number) => {
    if (score >= 80) return 'success';
    if (score >= 50) return 'warning';
    return 'default';
  };

  const columns: GridColDef[] = [
    {
      field: 'score',
      headerName: 'Score',
      width: 100,
      renderCell: (params: GridRenderCellParams) => (
        <Chip
          icon={<StarIcon />}
          label={params.value}
          color={getScoreColor(params.value as number)}
          size="small"
        />
      ),
    },
    {
      field: 'first_name',
      headerName: 'Имя',
      width: 130,
    },
    {
      field: 'last_name',
      headerName: 'Фамилия',
      width: 130,
    },
    {
      field: 'email',
      headerName: 'Email',
      width: 200,
      renderCell: (params: GridRenderCellParams) => (
        <Box sx={{ display: 'flex', alignItems: 'center', gap: 1 }}>
          <Typography variant="body2">{params.value}</Typography>
          <IconButton size="small" onClick={() => window.location.href = `mailto:${params.value}`}>
            <EmailIcon fontSize="small" />
          </IconButton>
        </Box>
      ),
    },
    {
      field: 'phone',
      headerName: 'Телефон',
      width: 150,
      renderCell: (params: GridRenderCellParams) =>
        params.value ? (
          <Box sx={{ display: 'flex', alignItems: 'center', gap: 1 }}>
            <Typography variant="body2">{params.value}</Typography>
            <IconButton size="small" onClick={() => window.location.href = `tel:${params.value}`}>
              <PhoneIcon fontSize="small" />
            </IconButton>
          </Box>
        ) : (
          '-'
        ),
    },
    {
      field: 'company',
      headerName: 'Компания',
      width: 180,
    },
    {
      field: 'position',
      headerName: 'Должность',
      width: 130,
    },
    {
      field: 'source',
      headerName: 'Источник',
      width: 120,
    },
    {
      field: 'status',
      headerName: 'Статус',
      width: 140,
      renderCell: (params: GridRenderCellParams) => (
        <Chip
          label={params.value}
          color={getStatusColor(params.value as string)}
          size="small"
        />
      ),
    },
    {
      field: 'last_contact',
      headerName: 'Последний контакт',
      width: 150,
      renderCell: (params: GridRenderCellParams) =>
        params.value ? new Date(params.value as string).toLocaleDateString('ru-RU') : '-',
    },
    {
      field: 'actions',
      headerName: 'Действия',
      width: 100,
      sortable: false,
      renderCell: (params: GridRenderCellParams) => (
        <Tooltip title="Редактировать">
          <IconButton
            size="small"
            onClick={() => handleOpenDialog(params.row as Lead)}
          >
            <EditIcon fontSize="small" />
          </IconButton>
        </Tooltip>
      ),
    },
  ];

  return (
    <Box>
      <Box sx={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', mb: 3 }}>
        <Typography variant="h4" sx={{ fontWeight: 700 }}>
          Управление лидами
        </Typography>
        <Button
          variant="contained"
          startIcon={<AddIcon />}
          onClick={() => handleOpenDialog()}
        >
          Добавить лид
        </Button>
      </Box>

      <Paper sx={{ height: 600, width: '100%' }}>
        <DataGrid
          rows={leads}
          columns={columns}
          loading={loading}
          pageSizeOptions={[10, 25, 50]}
          initialState={{
            pagination: {
              paginationModel: { pageSize: 10 },
            },
          }}
          checkboxSelection
          disableRowSelectionOnClick
        />
      </Paper>

      {/* Add/Edit Lead Dialog */}
      <Dialog open={openDialog} onClose={handleCloseDialog} maxWidth="sm" fullWidth>
        <DialogTitle>
          {selectedLead ? 'Редактировать лид' : 'Добавить новый лид'}
        </DialogTitle>
        <DialogContent>
          <Box sx={{ display: 'flex', flexDirection: 'column', gap: 2, mt: 2 }}>
            <TextField
              label="Имя"
              fullWidth
              defaultValue={selectedLead?.first_name}
            />
            <TextField
              label="Фамилия"
              fullWidth
              defaultValue={selectedLead?.last_name}
            />
            <TextField
              label="Email"
              type="email"
              fullWidth
              defaultValue={selectedLead?.email}
            />
            <TextField
              label="Телефон"
              fullWidth
              defaultValue={selectedLead?.phone}
            />
            <TextField
              label="Компания"
              fullWidth
              defaultValue={selectedLead?.company}
            />
            <TextField
              label="Должность"
              fullWidth
              defaultValue={selectedLead?.position}
            />
            <TextField
              select
              label="Источник"
              fullWidth
              defaultValue={selectedLead?.source || 'website'}
            >
              <MenuItem value="website">Веб-сайт</MenuItem>
              <MenuItem value="referral">Рекомендация</MenuItem>
              <MenuItem value="social_media">Соц. сети</MenuItem>
              <MenuItem value="email_campaign">Email кампания</MenuItem>
              <MenuItem value="organic">Органика</MenuItem>
              <MenuItem value="paid_ads">Реклама</MenuItem>
            </TextField>
            <TextField
              select
              label="Статус"
              fullWidth
              defaultValue={selectedLead?.status || 'new'}
            >
              <MenuItem value="new">Новый</MenuItem>
              <MenuItem value="contacted">Контакт</MenuItem>
              <MenuItem value="qualified">Квалифицирован</MenuItem>
              <MenuItem value="proposal">Предложение</MenuItem>
              <MenuItem value="negotiation">Переговоры</MenuItem>
              <MenuItem value="closed_won">Закрыт (успех)</MenuItem>
              <MenuItem value="closed_lost">Закрыт (отказ)</MenuItem>
            </TextField>
          </Box>
        </DialogContent>
        <DialogActions>
          <Button onClick={handleCloseDialog}>Отмена</Button>
          <Button onClick={handleSaveLead} variant="contained">
            Сохранить
          </Button>
        </DialogActions>
      </Dialog>
    </Box>
  );
};

export default LeadsManager;
